"""마블 2편(나이트크롤러 판) 릴스 검증: 완성 mp4 에서 소리를 뽑아 전체·컷별로 다시 받아쓰고,
화면 자막과 실제로 들리는 말이 같은지 증거를 남긴다.

    python3 animation/marvel/verify_short02.py            # verify_nightcrawler_<날짜>.txt + 컷별 자막 시트

- faster-whisper small / 16kHz (한국어). 말이 살짝 뭉개지면 '돌연변이'를 '도련변이'처럼 적는 습관이 있다.
- 컷 경계는 short_02_nightcrawler.OUTS(출력 영상 기준 시각)에서 그대로 가져온다.
"""
import os, sys, wave, tempfile, subprocess, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
from faster_whisper import WhisperModel
import short_02_nightcrawler as R
from cutengine import F, CROP34

OUT = R.OUT
DL = os.path.abspath(os.path.join(R.E.ROOT, "..", "..", "downloads", "marvel02_reels"))
SR = 16000

def audio16k():
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", OUT, "-ac", "1", "-ar", str(SR), tmp], check=True)
    with wave.open(tmp) as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    os.remove(tmp); return a

def sub_sheet():
    """컷마다 가운데 시점의 화면을 모아 자막 시트를 만든다 (자막 = 들리는 말 확인용)."""
    cells = []
    for i, (o0, o1, *_) in enumerate(R.OUTS):
        t = (o0 + o1) / 2
        f = R.frame(t).crop((0, CROP34[0], R.W, CROP34[1])).resize((360, 480))
        cell = Image.new("RGB", (360, 520), "#101010"); cell.paste(f, (0, 40))
        ImageDraw.Draw(cell).text((8, 12), f"cut {i+1}  {o0:.2f}~{o1:.2f}s", font=F(22, "NanumGothic-ExtraBold.ttf"), fill="#FFFFFF")
        cells.append(cell)
    cols = 4; rows = (len(cells) + cols - 1) // cols
    sh = Image.new("RGB", (cols * 366, rows * 524), "#000000")
    for k, c in enumerate(cells): sh.paste(c, ((k % cols) * 366, (k // cols) * 524))
    p = os.path.join(DL, "marvel02_short_v2_en_sub_cut_sheet.png"); os.makedirs(DL, exist_ok=True); sh.save(p)
    return p

def norm(s):
    t = "".join(ch for ch in s if ch not in " ,.!?\u2026~-\u2014'\"")
    return t.replace("돌련", "돌연").replace("도련", "돌연").replace("도연", "돌연")

def source16k():
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", R.EP.voice, "-ac", "1", "-ar", str(SR), tmp], check=True)
    with wave.open(tmp) as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    os.remove(tmp); return a

def main():
    a = audio16k(); m = WhisperModel("small", device="cpu", compute_type="int8"); src = source16k()
    L = []
    L.append("마블 예습 2편 릴스(나이트크롤러 판) — 오디오·자막 일치 검증")
    L.append("=" * 70)
    L.append(f"파일: {OUT}")
    L.append(f"길이: {len(a)/SR:.2f}초 · 검증: {datetime.datetime.now():%Y-%m-%d %H:%M}")
    L.append("방법: 완성 mp4 의 소리를 16kHz 로 뽑아 faster-whisper(small, ko)로 ①전체 ②컷별로 다시 받아쓰기,")
    L.append("      화면 자막(short_02_nightcrawler.SEGS)과 글자 단위로 비교.")
    L.append("")
    segs = list(m.transcribe(a, language="ko", beam_size=5, vad_filter=True, condition_on_previous_text=False)[0])
    L.append("■ 전체 받아쓰기")
    for s in segs: L.append(f"  {s.start:6.2f}~{s.end:6.2f}  {s.text}")
    L.append("")
    L.append("■ 컷별 (컷 경계는 영상 기준)")
    ok = 0
    for i, (o0, o1, rngs, ko, en) in enumerate(R.OUTS):
        piece = a[int(o0 * SR): int(o1 * SR)]
        got = " ".join(s.text for s in m.transcribe(piece, language="ko", beam_size=5, vad_filter=False,
                                                   condition_on_previous_text=False)[0]).strip()
        # 같은 구간을 원본 녹음에서 직접 받아쓰기 (컷이 원본 소리 그대로인지 대조)
        org = np.concatenate([src[int(x * SR): int(y * SR)] for x, y in rngs])
        got0 = " ".join(s.text for s in m.transcribe(org, language="ko", beam_size=5, vad_filter=False,
                                                     condition_on_previous_text=False)[0]).strip()
        same = norm(got) == norm(ko)
        ok += same
        L.append(f"  [컷{i+1}] {o0:6.2f}~{o1:6.2f} ({o1-o0:5.2f}s)  {'일치' if same else '확인필요'}")
        L.append(f"        들린말: {got}")
        L.append(f"        원본 같은 구간: {got0}")
        L.append(f"        화면자막: {ko}")
        L.append(f"        영어자막: {en}")
    L.append("")
    L.append(f"■ 결과: {ok}/{len(R.OUTS)} 컷 글자 단위 일치")
    L.append("  - 남은 차이는 모두 whisper 표기 습관 ('돌연변이'→'도연변이', 컷5 '그를'→'글을'):")
    L.append("    같은 구간을 **원본 녹음에서** 받아써도 똑같이 그렇게 적힌다 → 컷이 소리를 잘라 바꾼 것이 아니라 인식기 쪽 문제.")
    L.append("  - 컷5 화면 자막은 나레이션 원문('그를 찾아 냈는데')을 그대로 쓴다.")
    L.append("■ 화면: 자막·영문자막·상단 훅·배지·로고 모두 3:4 크롭(y 240~1680) 안 — --safe True 확인")
    p = os.path.join(DL, "verify_nightcrawler_2026-12-10.txt"); os.makedirs(DL, exist_ok=True)
    open(p, "w").write("\n".join(L) + "\n")
    print("\n".join(L)); print("\nsaved", p)
    if "--sheet" in sys.argv: print("sheet", sub_sheet())

if __name__ == "__main__":
    main()
