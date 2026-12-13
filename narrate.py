"""Voice-cloned narration pipeline for OmniVoice (VoiceStudio's local TTS engine).

Splits a story file into scenes (blank-line separated), generates each scene
in your own cloned voice from a short reference recording, and concatenates
everything into one final narration file.

Usage:
    python narrate.py \
        --story examples/story.txt \
        --ref_audio my_voice.wav \
        --ref_text "레퍼런스 녹음의 정확한 대본." \
        --outdir output
"""

import argparse
import difflib
import json
import logging
import os
import re

import numpy as np
import soundfile as sf
import torch

from omnivoice.models.omnivoice import OmniVoice
from omnivoice.utils.dtype import tts_dtype_name


def get_best_device() -> str:
    if torch.cuda.is_available():
        return "cuda"
    if torch.backends.mps.is_available():
        return "mps"
    return "cpu"


def load_scenes(path: str) -> list[str]:
    with open(path, encoding="utf-8") as f:
        text = f.read()
    return [s.strip() for s in text.split("\n\n") if s.strip()]


# A line "devil: 흐하하!" is read in the devil voice; the tag must name a voice
# (or alias) given with --voices, otherwise the line is ordinary text.
_TAG = re.compile(r"^\s*([^\s:：]{1,16})\s*[:：]\s*(.+)$")


def split_speakers(scene: str, known: dict[str, str], default: str) -> list[tuple[str, str]]:
    """[(voice, text), ...] for one scene; neighbouring lines of the same
    voice are joined so each voice reads its part in one go."""
    segments: list[tuple[str, str]] = []
    for line in scene.splitlines():
        line = line.strip()
        if not line:
            continue
        voice, text = default, line
        m = _TAG.match(line)
        if m and m.group(1).lower() in known:
            voice, text = known[m.group(1).lower()], m.group(2).strip()
        if segments and segments[-1][0] == voice:
            segments[-1] = (voice, segments[-1][1] + " " + text)
        else:
            segments.append((voice, text))
    return segments


_SENT = re.compile(r"(?<=[.!?…])\s+")


def _bare(text: str) -> str:
    # Lower case so an English line's check ignores capitals ("Tiger" heard as "tiger").
    return re.sub(r"[^\w]", "", text or "").lower()


def match_hint(heard: str, hint: str, threshold: float = 0.9) -> tuple[str | None, float]:
    """The run of whole sentences in hint that reads like heard (the passage's
    own transcription), to fix its spelling. None if no run is close enough --
    then the heard words stay, since they are what the audio actually says."""
    sentences = [x.strip() for x in _SENT.split(hint.strip()) if x.strip()]
    target, best, best_ratio = _bare(heard), None, 0.0
    for i in range(len(sentences)):
        for j in range(i + 1, len(sentences) + 1):
            cand = " ".join(sentences[i:j])
            ratio = difflib.SequenceMatcher(None, target, _bare(cand)).ratio()
            if ratio > best_ratio:
                best, best_ratio = cand, ratio
    # Same length too: a spelling fix keeps the syllable count, while a stray
    # "습니다" at an edge adds syllables the known sentences don't have.
    if best is None or best_ratio < threshold or abs(len(_bare(best)) - len(target)) > 1:
        return None, best_ratio
    return best, best_ratio


def edge_extra(heard: str, expected: str) -> tuple[int, int]:
    """Syllables heard before / after the expected text (spaces and marks
    ignored): a stray "습니다" at a line's start or end shows up here."""
    h, x = _bare(heard), _bare(expected)
    blocks = [b for b in difflib.SequenceMatcher(None, h, x, autojunk=False).get_matching_blocks() if b.size]
    if not blocks:
        return len(h), 0
    first, last = blocks[0], blocks[-1]
    lead = max(0, first.a - first.b)
    trail = max(0, (len(h) - (last.a + last.size)) - (len(x) - (last.b + last.size)))
    return lead, trail


_PIECE_END = re.compile(r"(?<=[.!?…~])\s+")


def pieces_of(text: str, max_seconds: float, rate: float = 5.0, min_seconds: float = 2.0) -> list[str]:
    """Whole sentences grouped into pieces of at most max_seconds (estimated
    at `rate` syllables a second); a piece shorter than min_seconds is joined
    to its neighbour, since a very short piece is the one made in a whisper or
    padded with stray sounds."""
    est = lambda t: len(_bare(t)) / rate  # noqa: E731
    out: list[str] = []
    for sent in (x.strip() for x in _PIECE_END.split(text.strip()) if x.strip()):
        if out and (est(out[-1]) < min_seconds or est(out[-1] + sent) <= max_seconds):
            out[-1] += " " + sent
        else:
            out.append(sent)
    if len(out) > 1 and est(out[-1]) < min_seconds:
        last = out.pop()
        out[-1] += " " + last
    return out


def squeal_spans(wav: np.ndarray, sr: int, min_frames: int = 3) -> list[tuple[int, int]]:
    """Sample ranges where the voice turned into a whistle: loud 50 ms frames
    whose strongest pitch is above 1.2 kHz and tonal (a laugh like "흐흐흐" or
    a drawn-out "~아" sometimes comes out as a 1.4-2.2 kHz "삐이잉").
    Speech's strongest peak sits lower, and hissing "ㅅ" sounds are noisy."""
    n = int(0.05 * sr)
    frames = len(wav) // n
    if frames < min_frames:
        return []
    rms = np.sqrt(np.mean(wav[: frames * n].reshape(frames, n) ** 2, axis=1))
    loud = rms[rms > 1e-4]
    if loud.size == 0:
        return []
    ref = float(np.percentile(loud, 90))
    win = np.hanning(n)
    freqs = np.fft.rfftfreq(n, 1 / sr)
    hit = np.zeros(frames, dtype=bool)
    for i in range(frames):
        if rms[i] < 0.4 * ref:
            continue
        spec = np.abs(np.fft.rfft(wav[i * n:(i + 1) * n] * win)) + 1e-9
        flat = float(np.exp(np.mean(np.log(spec))) / np.mean(spec))
        hit[i] = freqs[int(np.argmax(spec))] > 1200 and flat < 0.4
    spans, start = [], None
    for i in range(frames + 1):
        h = i < frames and hit[i]
        if h and start is None:
            start = i
        elif not h and start is not None:
            if i - start >= min_frames:
                spans.append((start * n, i * n))
            start = None
    return spans


def silence_split(wav: np.ndarray, sr: int, min_gap: float = 0.2) -> list[int]:
    """Sample positions in the middle of each silence of at least min_gap."""
    frame = int(0.02 * sr)
    n = len(wav) // frame
    if n < 3:
        return []
    rms = np.sqrt(np.mean(wav[: n * frame].reshape(n, frame) ** 2, axis=1))
    quiet = rms < rms.max() * 0.02
    cuts, start = [], None
    for i in range(n + 1):
        q = i < n and quiet[i]
        if q and start is None:
            start = i
        elif not q and start is not None:
            if (i - start) * frame >= min_gap * sr and start > 0 and i < n:
                cuts.append((start + i) // 2 * frame)
            start = None
    return cuts


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    p.add_argument("--story", required=True, help="Text file; scenes separated by a blank line")
    p.add_argument("--ref_audio", default=None, help="Clean reference recording of your voice (wav)")
    p.add_argument(
        "--ref_text",
        default=None,
        help="Exact transcript of ref_audio, trimmed to the same 3-10s passage as the audio. "
        "Omit to let the engine auto-pick and transcribe the best short passage itself.",
    )
    p.add_argument("--language", default="Korean")
    p.add_argument("--outdir", default="output")
    p.add_argument("--model", default="k2-fsa/OmniVoice")
    p.add_argument("--num_step", type=int, default=32, help="Diffusion steps; higher = better quality, slower")
    p.add_argument("--guidance_scale", type=float, default=2.0)
    p.add_argument("--speed", type=float, default=1.0)
    p.add_argument(
        "--chunk_seconds",
        type=float,
        default=15.0,
        help="Split a long scene into pieces of about this many seconds; every piece re-reads "
        "the voice sample, so shorter pieces drift less from the real voice",
    )
    p.add_argument(
        "--chunk_threshold",
        type=float,
        default=30.0,
        help="Only split scenes estimated to be longer than this many seconds",
    )
    p.add_argument(
        "--voices",
        default=None,
        help='JSON: name -> [audio path, transcript or null, settings or null]. Overrides --ref_audio/--ref_text',
    )
    p.add_argument("--default_voice", default=None, help="Voice for untagged lines (default: first in --voices)")
    p.add_argument("--aliases", default=None, help='JSON: extra tag -> voice name, e.g. {"해설": "reviewer"}')
    p.add_argument("--retries", type=int, default=2, help="Re-make a line up to this many times when stray words are heard at its edges")
    p.add_argument("--segment_gap_seconds", type=float, default=0.4, help="Silence between speakers in one scene")
    p.add_argument("--gap_seconds", type=float, default=0.9, help="Silence inserted between scenes")
    p.add_argument("--tail_seconds", type=float, default=2.0, help="Quiet left after the last word, so the ending can sink in")
    p.add_argument(
        "--calm",
        action="store_true",
        help="Gentle bedtime reading: one sentence at a time, about 15%% slower, "
        "1.3s after each sentence, 1.1s around dialogue and 2.5s between scenes",
    )
    return p


def main() -> None:
    logging.basicConfig(format="%(asctime)s %(levelname)s %(message)s", level=logging.INFO)
    args = build_parser().parse_args()

    os.makedirs(args.outdir, exist_ok=True)
    scenes = load_scenes(args.story)
    if not scenes:
        raise SystemExit(f"No scenes found in {args.story} (separate scenes with a blank line)")
    logging.info("%d scene(s) found in %s", len(scenes), args.story)

    device = get_best_device()
    logging.info("Loading OmniVoice (%s) on %s ...", args.model, device)
    model = OmniVoice.from_pretrained(
        args.model, device_map=device, dtype=getattr(torch, tts_dtype_name(device))
    )

    base = {
        "chunk_seconds": args.chunk_seconds,
        "chunk_threshold": args.chunk_threshold,
        "guidance_scale": args.guidance_scale,
        "num_step": args.num_step,
    }
    if args.voices:
        voices = {
            k: (v[0], v[1], {**base, **((v[2] if len(v) > 2 else None) or {})}, v[3] if len(v) > 3 else None)
            for k, v in json.loads(args.voices).items()
        }
    elif args.ref_audio:
        voices = {"main": (args.ref_audio, args.ref_text, base, None)}
    else:
        raise SystemExit("Give --voices or --ref_audio")
    default = args.default_voice if args.default_voice in voices else next(iter(voices))
    known = {k.lower(): k for k in voices}
    for tag, name in (json.loads(args.aliases) if args.aliases else {}).items():
        known[tag.lower()] = name if name in voices else default

    prompts: dict = {}

    def prompt_for(name: str):
        # One voice sample per voice, reused for every line it reads.
        if name in prompts:
            return prompts[name]
        audio, text, _, hint = voices[name]
        if text is not None:
            try:
                prompts[name] = model.create_voice_clone_prompt(ref_audio=audio, ref_text=text)
            except ValueError as exc:
                # A transcript only works for up to 20s of audio; use the whole clip instead.
                logging.warning("voice %s: transcript not usable (%s) -- auto-selecting a passage", name, exc)
                text = None
        if text is None:
            if getattr(model, "_asr_pipe", None) is None:
                # The library's implicit fallback refuses to download an ASR model, so load it explicitly.
                logging.info("loading ASR for automatic reference transcription ...")
                model.load_asr_model()
            prompts[name] = model.create_voice_clone_prompt(ref_audio=audio, ref_text=None)
            if hint:
                # The sample's words must match its audio exactly, or the clone
                # tacks the unmatched sounds onto its own lines. Keep what was
                # heard; only swap in the known wording when it is the same text.
                heard = prompts[name].ref_text
                fixed, ratio = match_hint(heard, hint)
                logging.info("voice %s heard: %s | hint match %.2f -> %s", name, heard, ratio, fixed or "(keep heard)")
                if fixed:
                    prompts[name] = model.create_voice_clone_prompt(ref_audio=audio, ref_text=fixed)
        p = prompts[name]
        logging.info(
            "voice sample %s: %s | %.1fs | transcript: %s",
            name, audio, p.ref_audio_tokens.shape[-1] / model.audio_tokenizer.config.frame_rate, p.ref_text,
        )
        return p

    stats = {"lines": 0, "flagged": 0, "still": 0}
    english = args.language.lower().startswith("en")
    calm = args.calm and not english
    if calm:
        # A storyteller's breathing for little listeners: 1.2-1.5s after a
        # sentence so the picture can form, about 1s around dialogue, 2-3s at
        # a scene change. Made with the engine reading several sentences in
        # one go, sentence ends were only about 0.3s apart.
        args.segment_gap_seconds = max(args.segment_gap_seconds, 0.75)
        args.gap_seconds = max(args.gap_seconds, 1.6)
        args.tail_seconds = max(args.tail_seconds, 2.0)

    def make(name: str, text: str):
        cfg = voices[name][2]
        audios = model.generate(
            text=text,
            language=args.language,
            voice_clone_prompt=prompt_for(name),
            num_step=int(cfg["num_step"]),
            guidance_scale=float(cfg["guidance_scale"]),
            # A voice may read slower or faster. English is read a bit slower still:
            # the Korean voice samples otherwise rush English sentences together.
            # Calm reading is slowed the same way, to about 280 syllables a minute.
            speed=float(cfg.get("speed", args.speed)) * (0.85 if english else (0.95 if calm else 1.0)),
            # Pieces are already split by sentence (pieces_of): the engine
            # must not split them again, or a whisper or stray sound inside
            # one of its own chunks slips past the per-piece check.
            audio_chunk_duration=float(cfg["chunk_seconds"]),
            audio_chunk_threshold=1e6,
        )
        return audios[0]

    def hear(wav) -> str:
        """Transcribe made audio. Whisper reads 30s at a time; a longer line
        needs timestamp mode, or the recognizer refuses it."""
        arr = (wav.detach().cpu().float().numpy() if torch.is_tensor(wav) else np.asarray(wav, dtype=np.float32)).reshape(-1)
        out = model._asr_pipe({"array": arr, "sampling_rate": model.sampling_rate},
                              return_timestamps=len(arr) > 28 * model.sampling_rate)
        return out["text"].strip()

    levels: dict[str, list[float]] = {}  # per voice: loudness of the pieces made so far
    # Every piece is brought to one loudness: the engine copies each voice
    # sample's own volume, so a quietly recorded voice came out ten times
    # softer than the narrator. 0.075 is the narrator's usual level.
    target_level = 0.075

    def level(wav) -> float:
        arr = wav.squeeze().detach().cpu().float().numpy() if torch.is_tensor(wav) else wav
        frame = int(0.02 * model.sampling_rate)
        n = len(arr) // frame
        if n == 0:
            return 0.0
        return float(np.percentile(np.sqrt(np.mean(arr[: n * frame].reshape(n, frame) ** 2, axis=1)), 90))

    # Shouts: a sudden loud word ("그래!", "됐다!", a villain's yell) hurts the
    # ears next to the even narration. Measured over 50+ finished stories, the
    # loudest 0.2 s of normal speech sits at most ~7 dB above the common level
    # (target_level); the painful ones were +8.5 to +17 dB. A piece louder than
    # SHOUT_RETRY_DB is made again, and whatever is still above SHOUT_CAP_DB
    # after the retries is turned down smoothly to that level.
    SHOUT_RETRY_DB, SHOUT_CAP_DB = 8.5, 7.5

    def loud_windows(arr: np.ndarray, sr: int, win: float = 0.2, hop: float = 0.01) -> np.ndarray:
        w, h = int(win * sr), int(hop * sr)
        n = max(0, (len(arr) - w) // h + 1)
        if n == 0:
            return np.zeros(0, dtype=np.float32)
        sq = np.concatenate([[0.0], np.cumsum(arr.astype(np.float64) ** 2)])
        idx = np.arange(n) * h
        return np.sqrt((sq[idx + w] - sq[idx]) / w).astype(np.float32)

    def shout_db(arr: np.ndarray) -> float:
        """How far the loudest 0.2 s rises above the piece's own level (dB)."""
        lv = level(arr)
        env = loud_windows(arr, model.sampling_rate)
        if lv <= 1e-5 or len(env) == 0:
            return 0.0
        return float(20 * np.log10(env.max() / lv + 1e-9))

    def tame_shouts(name: str, wav: np.ndarray) -> np.ndarray:
        """Turn down only the parts louder than SHOUT_CAP_DB above target_level,
        with a smooth gain (no clicks), leaving the rest of the piece untouched."""
        sr = model.sampling_rate
        cap = target_level * 10 ** (SHOUT_CAP_DB / 20)
        env = loud_windows(wav, sr)
        if len(env) == 0 or env.max() <= cap:
            return wav
        g = np.minimum(1.0, cap / np.maximum(env, 1e-9))
        k = 20  # hold the lowest gain over 0.2 s, then ease it over 0.1 s
        g = np.lib.stride_tricks.sliding_window_view(np.pad(g, (k // 2, k - k // 2 - 1), mode="edge"), k).min(axis=1)
        g = np.convolve(np.pad(g, (5, 4), mode="edge"), np.ones(10) / 10, mode="valid")
        h = int(0.01 * sr)
        t = np.arange(len(g)) * h + int(0.1 * sr)
        gain = np.interp(np.arange(len(wav)), t, g).astype(wav.dtype)
        logging.info("  %s: turned down a shout by %.1f dB", name, -20 * np.log10(float(g.min())))
        return wav * gain

    def judge(name: str, text: str, wav) -> dict | None:
        """Listen to a made line. Flags: a stray word at its start/end (a
        sample's leftover "습니다"), stray syllables inside it (a fragment
        like "호피" tacked on between sentences), words missing, or a line
        made in a whisper. None if the check itself failed."""
        try:
            heard = hear(wav)
        except Exception as exc:  # noqa: BLE001 -- the check must never cost a line
            logging.warning("  line check skipped (%s)", exc)
            return None
        lead, trail = edge_extra(heard, text)
        h, x = len(_bare(heard)), max(1, len(_bare(text)))
        r = {"lead": lead, "trail": trail, "extra": max(0, h - x), "cover": h / x,
             "quiet": len(levels.get(name, [])) >= 2 and level(wav) < 0.35 * float(np.median(levels[name]))}
        arr = wav.squeeze().detach().cpu().float().numpy() if torch.is_tensor(wav) else wav
        r["squeal"] = len(squeal_spans(arr, model.sampling_rate))
        r["shout"] = shout_db(arr) > SHOUT_RETRY_DB
        r["bad"] = (lead >= 1 or trail >= 1 or r["extra"] >= 3 or r["cover"] < 0.6 or r["quiet"] or r["squeal"] > 0
                    or r["shout"])
        r["score"] = (lead + trail + r["extra"] + (20 if r["cover"] < 0.6 else 0) + (20 if r["quiet"] else 0)
                      + 15 * r["squeal"] + (10 if r["shout"] else 0))
        return r

    def speak_piece(name: str, text: str) -> np.ndarray:
        """Make a piece, listen to it, and re-make it (up to --retries times)
        when it comes out with stray sounds, missing words or in a whisper."""
        stats["lines"] += 1
        if getattr(model, "_asr_pipe", None) is None:
            model.load_asr_model()
        best, best_r = None, None
        for attempt in range(args.retries + 1):
            audio = make(name, text)
            r = judge(name, text, audio)
            if r is None:
                best, best_r = audio, None
                break
            if best is None or r["score"] < best_r["score"]:
                best, best_r = audio, r
            if not r["bad"]:
                break
            if attempt == 0:
                stats["flagged"] += 1
            logging.info("  %s: retry %d -- stray before %d / after %d / inside %d syllables, heard %.0f%%%s",
                         name, attempt + 1, r["lead"], r["trail"], r["extra"], 100 * r["cover"],
                         (", whispered" if r["quiet"] else "") + (", whistle" if r["squeal"] else "")
                         + (", shout" if r["shout"] else ""))
        wav = best.squeeze().detach().cpu().float().numpy()
        if best_r is None:
            return even_out(name, wav)
        edge = best_r["lead"] + best_r["trail"]
        if edge >= 1:
            # Last resort: a stray word usually sits behind a short silence at
            # the very start or end -- drop that piece if the rest then reads right.
            cuts = silence_split(wav, model.sampling_rate)
            for lo, hi in ((cuts[0] if cuts else None, None), (None, cuts[-1] if cuts else None)):
                if lo is None and hi is None:
                    continue
                trial = wav[lo or 0: hi or len(wav)]
                try:
                    heard = hear(trial)
                except Exception as exc:  # noqa: BLE001
                    logging.warning("  edge trim skipped (%s)", exc)
                    break
                lead, trail = edge_extra(heard, text)
                missing = len(_bare(text)) - len(_bare(heard))
                if lead + trail < edge and missing <= 2:
                    logging.info("  %s: cut a stray piece at the %s", name, "start" if lo else "end")
                    wav, edge = trial, lead + trail
            best_r["bad"] = edge >= 1 or best_r["extra"] >= 3 or best_r["cover"] < 0.6 or best_r["quiet"]
        # Only a clear whistle (0.2 s or longer) is cut: a shorter hit may be a high vowel.
        spans = squeal_spans(wav, model.sampling_rate, min_frames=4)
        if spans:
            # Still whistling after the retries: silence just those bits (with short fades).
            wav = wav.copy()
            fade = int(0.02 * model.sampling_rate)
            for a, b in spans:
                a2, b2 = max(0, a - fade), min(len(wav), b + fade)
                wav[a2:a] *= np.linspace(1, 0, a - a2, dtype=wav.dtype)
                wav[a:b] = 0
                wav[b:b2] *= np.linspace(0, 1, b2 - b, dtype=wav.dtype)
            logging.info("  %s: silenced %d whistle bit(s)", name, len(spans))
            best_r["bad"] = edge >= 1 or best_r["extra"] >= 3 or best_r["cover"] < 0.6 or best_r["quiet"]
        if best_r["bad"]:
            stats["still"] += 1
        return even_out(name, wav)

    def even_out(name: str, wav: np.ndarray) -> np.ndarray:
        """Bring a piece to the common loudness (no louder than full scale)."""
        lv = level(wav)
        levels.setdefault(name, []).append(lv)
        if lv <= 1e-5:
            return wav
        wav = tame_shouts(name, wav * min(15.0, max(0.25, target_level / lv)))
        peak = float(np.abs(wav).max())
        return wav * (0.97 / peak) if peak > 0.97 else wav

    # English: one sentence (or "..." phrase) per piece with a longer breath between,
    # so "Once upon a time... (pause) on a snowy night" is heard as written.
    # Calm: each piece is one sentence, so this is the pause after a sentence.
    piece_gap = np.zeros(int((0.6 if calm or english else 0.35) * model.sampling_rate), dtype=np.float32)

    def speak(name: str, text: str) -> np.ndarray:
        """A line in pieces of whole sentences (about chunk_seconds each),
        each made and checked on its own, joined by a short pause."""
        out: list[np.ndarray] = []
        # English is read at about 14 letters a second, Korean at about 5 syllables.
        if english:
            parts = pieces_of(text, 4.0, rate=14.0, min_seconds=0.7)
        elif calm:
            # One sentence a piece; only a very short one ("고마워.") rides with
            # its neighbour, since a tiny piece tends to come out whispered.
            parts = pieces_of(text, 0.0, min_seconds=1.2)
        else:
            parts = pieces_of(text, float(voices[name][2]["chunk_seconds"]))
        for k, piece in enumerate(parts):
            wav = speak_piece(name, piece)
            fade = min(len(wav) // 4, int(0.01 * model.sampling_rate))
            if fade:
                wav = wav.copy()
                wav[:fade] *= np.linspace(0, 1, fade, dtype=wav.dtype)
                wav[-fade:] *= np.linspace(1, 0, fade, dtype=wav.dtype)
            if k:
                out.append(piece_gap)
            out.append(wav)
        return np.concatenate(out)

    gap = np.zeros(int(args.gap_seconds * model.sampling_rate), dtype=np.float32)
    seg_gap = np.zeros(int(args.segment_gap_seconds * model.sampling_rate), dtype=np.float32)
    pieces: list[np.ndarray] = []

    # Where every scene and line sits in the final audio, for syncing pictures,
    # subtitles and sound effects to it later (timeline.json).
    timeline: list[dict] = []
    sr = model.sampling_rate
    clock = 0  # samples so far in the full story

    for i, scene in enumerate(scenes, 1):
        segments = split_speakers(scene, known, default)
        logging.info("[%d/%d] generating (%s): %s...", i, len(scenes), ", ".join(v for v, _ in segments), scene[:50])
        parts: list[np.ndarray] = []
        lines: list[dict] = []
        at = clock
        for j, (name, text) in enumerate(segments):
            if j:
                parts.append(seg_gap)
                at += len(seg_gap)
            line_wav = speak(name, text)
            parts.append(line_wav)
            lines.append({"voice": name, "text": text, "start": round(at / sr, 3), "end": round((at + len(line_wav)) / sr, 3)})
            at += len(line_wav)
        wav = np.concatenate(parts)
        timeline.append({"scene": i, "start": round(clock / sr, 3), "end": round((clock + len(wav)) / sr, 3), "lines": lines})
        clock += len(wav) + (len(gap) if i != len(scenes) else 0)
        scene_path = os.path.join(args.outdir, f"scene_{i:02d}.wav")
        sf.write(scene_path, wav, model.sampling_rate)
        logging.info("  saved %s", scene_path)
        pieces.append(wav)
        if i != len(scenes):
            pieces.append(gap)

    logging.info("line check: %d line(s), %d needed a retry, %d still not clean after retries",
                 stats["lines"], stats["flagged"], stats["still"])
    pieces.append(np.zeros(int(args.tail_seconds * model.sampling_rate), dtype=np.float32))
    full = np.concatenate(pieces)
    full_path = os.path.join(args.outdir, "full_story.wav")
    sf.write(full_path, full, model.sampling_rate)
    logging.info("Done. Full narration: %s (%.1fs)", full_path, len(full) / model.sampling_rate)
    with open(os.path.join(args.outdir, "timeline.json"), "w", encoding="utf-8") as f:
        json.dump({"duration": round(len(full) / sr, 3), "scenes": timeline}, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
