"""Write an original, gentle chiptune loop for the videos (no samples, nothing copied).

    python3 scripts/make_bgm.py animation/music/hero_loop.wav

Four chords (C G Am F), a soft triangle arpeggio, a square bass and a small
melody, 100 bpm, 16 bars (about 38 s), made to loop seamlessly. The video
maker plays it far below the voice and ducks it further while someone talks.
"""

import sys
import wave

import numpy as np

SR = 32000
BPM = 100
BEAT = 60 / BPM
NOTE = {n: i for i, n in enumerate("C C# D D# E F F# G G# A A# B".split())}


def freq(name, octave):
    return 440.0 * 2 ** ((NOTE[name] + 12 * (octave + 1) - 69) / 12)


def tone(f, dur, kind="tri", vol=0.3):
    t = np.arange(int(SR * dur)) / SR
    ph = (t * f) % 1.0
    w = {"tri": 4 * np.abs(ph - 0.5) - 1, "sq": np.where(ph < 0.5, 1.0, -1.0) * 0.6, "pulse": np.where(ph < 0.25, 1.0, -1.0) * 0.5}[kind]
    env = np.minimum(1, t / 0.01) * np.exp(-t * 3.0)          # quick attack, soft decay
    return w * env * vol


def main(out):
    chords = [("C", ["C", "E", "G"]), ("G", ["G", "B", "D"]), ("A", ["A", "C", "E"]), ("F", ["F", "A", "C"])]
    melody = [  # one note a beat, per 4-bar phrase (16 beats); None = rest
        ["E", "G", "C", "G", "D", "G", "B", None, "C", "E", "A", "E", "C", "A", "F", None],
        ["G", "E", "C", "E", "B", "D", "G", "D", "A", "C", "E", "C", "A", "F", "C", None],
    ]
    bars = 16
    total = np.zeros(int(SR * BEAT * 4 * bars) + SR)
    for bar in range(bars):
        root, notes = chords[bar % 4]
        t0 = bar * 4 * BEAT
        for k in range(8):                                     # arpeggio in eighths
            n = notes[[0, 1, 2, 1, 0, 1, 2, 1][k]]
            s = tone(freq(n, 4), BEAT / 2, "tri", 0.22)
            i = int(SR * (t0 + k * BEAT / 2)); total[i : i + len(s)] += s
        for k in range(4):                                     # bass on each beat
            s = tone(freq(root, 2), BEAT * 0.9, "sq", 0.16 if k % 2 == 0 else 0.10)
            i = int(SR * (t0 + k * BEAT)); total[i : i + len(s)] += s
        phrase = melody[(bar // 4) % 2]
        for k in range(4):                                     # melody
            n = phrase[(bar % 4) * 4 + k]
            if n:
                s = tone(freq(n, 5), BEAT * 0.95, "pulse", 0.10)
                i = int(SR * (t0 + k * BEAT)); total[i : i + len(s)] += s
    loop = int(SR * BEAT * 4 * bars)
    total[: SR] += total[loop : loop + SR]                     # fold the last decays back for a clean loop
    total = total[:loop]
    total = total / np.max(np.abs(total)) * 0.8
    with wave.open(out, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((total * 32767).astype(np.int16).tobytes())
    print(out, round(loop / SR, 1), "s")


if __name__ == "__main__":
    main(sys.argv[1])
