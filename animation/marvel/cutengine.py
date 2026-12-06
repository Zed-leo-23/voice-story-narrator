"""마블 예습 컷 엔진 (4편부터). 3편 long_03_v2.py 의 그리기(배경·인물·효과·숨쉬기·배경 움직임)를 그대로 쓰고,
  - 입모양: 말하는 자세(_t, 또는 "~" 표시)의 인물은 나레이션 소리 크기(RMS)에 맞춰 L0/L1/L2 로 입을 연다
  - 컷마다 따로 렌더 → 바뀐 컷만 다시 렌더(캐시) + 코어 병렬 → 이어 붙이기
  - 미리보기는 --preview (긴 영상 1280x720, 쇼츠 540x960)
  - 쇼츠 세이프존: 제목·자막·핵심 그림을 위 SAFE_TOP ~ 아래 SAFE_BOTTOM 안에
  - 검사: --measure (정지 구간·컷 길이·인물 겹침), 쇼츠는 3:4 크롭 캡처
카메라는 고정 (컷 안에서 줌·팬·흔들림·플래시 없음), 컷 전환 휘프 없음.
"""
import hashlib, json, math, os, re, subprocess, sys, tempfile, wave
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "scripts")); sys.path.insert(0, HERE)
import make_short
from make_short import sentences
_argv = sys.argv; sys.argv = [sys.argv[0]]
os.environ.setdefault("VER", "21")
import long_03_v2 as L3            # 3편의 그리기 도구 (stamp·fx·PROPS·ambient …)
import action_03 as A              # 만화 효과음
sys.argv = _argv
L3.V21 = True; L3.V22 = False

ENGINE_VERSION = "4.0"
FPS, SR = 30, 44100
MOUTH = {"hlk": (29, 21, 8), "thn": (31, 22, 7), "hbk": (31, 22, 6), "rkt": (23, 28, 4), "grt": (23, 16, 4)}   # 큰 틀·특별한 인물의 입 위치 (x, y, 폭)
SAFE_TOP, SAFE_BOTTOM = 290, 1500          # 쇼츠 세이프존 (유튜브 채널 그리드 3:4 크롭 = y 240~1680)
CROP34 = (240, 1680)
FONTS = os.path.join(ROOT, "animation", "fonts")
def F(size, name="BlackHanSans-Regular.ttf"): return ImageFont.truetype(os.path.join(FONTS, name), size)
YEL, ORG = "#FFE033", "#FF8A1A"

# ---------------------------------------------------------------- 문장 → 컷 (3편과 같은 규칙: 같은 장면 안에서 5~10초로 묶고, 짧으면 합치고, 12초 넘으면 나눔)
def load_sentences(tl):
    S = []
    for sc in tl["scenes"]:
        for l in sc["lines"]:
            ps = sentences(l["text"]); tot = sum(len(p) for p in ps); k = 0
            for p in ps:
                a = l["start"] + (l["end"] - l["start"]) * k / tot; k += len(p)
                S.append([sc["scene"], a, l["start"] + (l["end"] - l["start"]) * k / tot, p, l["voice"]])
    return S

def make_cuts(S, dur, group=10.5, short=4.5, maxlen=12):
    cuts = []
    for s in S:
        if cuts and cuts[-1]["sc"] == s[0] and s[2] - cuts[-1]["a"] <= group: cuts[-1]["b"] = s[2]; cuts[-1]["s"].append(s)
        else: cuts.append({"sc": s[0], "a": s[1], "b": s[2], "s": [s]})
    def split(m):
        mid = (m["a"] + m["b"]) / 2; i = min(range(1, len(m["s"])), key=lambda j: abs(m["s"][j][1] - mid))
        return [{"sc": m["sc"], "a": m["a"], "b": m["s"][i][1], "s": m["s"][:i]}, {"sc": m["sc"], "a": m["s"][i][1], "b": m["b"], "s": m["s"][i:]}]
    out = []
    for c in cuts:
        if out and c["b"] - c["a"] < short and out[-1]["sc"] == c["sc"]:
            m = out[-1]; m["b"] = c["b"]; m["s"] += c["s"]
            if m["b"] - m["a"] > maxlen: out[-1:] = split(m)
        else: out.append(c)
    out[0]["a"] = 0.0
    for i in range(len(out) - 1): out[i]["b"] = out[i + 1]["a"]
    out[-1]["b"] = dur
    res = []
    for m in out: res += split(m) if m["b"] - m["a"] > maxlen and len(m["s"]) > 1 else [m]
    return res

# ---------------------------------------------------------------- 에피소드
class Episode:
    def __init__(self, rec, voice, out, layout, specs, label="", title=None, keywords=(), frames=None, cuts=None, group=10.5):
        self.rec = os.path.join(ROOT, "recordings", rec); self.voice = os.path.join(self.rec, voice)
        self.out = os.path.join(self.rec, out); self.layout = layout; self.label = label; self.title = title or []
        self.keywords = list(keywords); self.frames = frames or {}
        self.tl = json.load(open(os.path.join(self.rec, "timeline.json"), encoding="utf-8")); self.dur = self.tl["duration"]
        self.S = load_sentences(self.tl)
        self.cuts = cuts(self) if callable(cuts) else make_cuts(self.S, self.dur, group=group)
        self.specs = specs; self.preview = False
        self._rms = None
        self.sway = True        # False: 인물 숨쉬기·좌우 흔들림 없음 (5편부터)
        self.logo = False       # True: 긴 영상 오른쪽 위에 '엉뚱한 동화극장' 로고 고정
        self.rev = ""           # 에피소드별 그림 규칙이 바뀌면 바꿔서 캐시를 새로 만든다

    # ---- 크기
    def size(self):
        if self.layout == "long": return (1280, 720) if self.preview else (1920, 1080)
        return (540, 960) if self.preview else (1080, 1920)

    # ---- 입모양: 나레이션 RMS (10ms 단위)
    def rms(self):
        if self._rms is None:
            tmp = tempfile.mktemp(suffix=".wav")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", self.voice, "-ac", "1", "-ar", "16000", tmp], check=True)
            with wave.open(tmp) as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
            os.remove(tmp); b = 160; n = len(a) // b
            r = np.sqrt(np.mean(a[: n * b].reshape(n, b) ** 2, axis=1)); p = np.percentile(r[r > 0.005], 60) if (r > 0.005).any() else 0.05
            self._rms = (r, p)
        return self._rms
    def mouth(self, T):
        r, p = self.rms(); i = int(T * 100)
        if i >= len(r): return 0
        v = max(r[max(0, i - 1): i + 2])
        return 0 if v < p * 0.35 else (1 if v < p * 1.1 else 2)

    # ---- 그림 (192x108 작은 판)
    def cut_at(self, T): return max(i for i, c in enumerate(self.cuts) if c["a"] <= T + 1e-6)
    def small(self, T):
        ci = self.cut_at(T); c = self.cuts[ci]; sp = self.specs[ci]; k = (T - c["a"]) / (c["b"] - c["a"])
        cv = L3.img(sp["bg"]).copy(); d = ImageDraw.Draw(cv)
        L3.ambient(cv, d, sp["bg"], T)
        for e in sp["fx"]:
            if e[0] in ("prop", "clouds"): L3.fx(cv, d, T, k, e, c["a"], c["b"])
        self._boxes = []
        for keys in sp["a"]: self.actor(cv, d, T, k, keys)
        for e in sp["fx"]:
            if e[0] not in ("prop", "clouds"): L3.fx(cv, d, T, k, e, c["a"], c["b"])
        return cv

    def actor(self, cv, d, T, k, keys):
        """3편 actor() 와 같고, 입모양과 겹침 검사용 상자를 더한다."""
        if k < keys[0][0]: return
        i = max(j for j in range(len(keys)) if keys[j][0] <= k)
        t0, x0, y0, pose = keys[i]
        if i + 1 < len(keys):
            t1, x1, y1, _ = keys[i + 1]; u = L3.ease((k - t0) / max(1e-6, t1 - t0)); x, y = L3.lerp(x0, x1, u), L3.lerp(y0, y1, u); moving = abs(x1 - x0) > 0.5
        else: x, y, moving, x1 = x0, y0, False, x0
        if pose is None: return
        talk = "~" in pose; pose = pose.replace("~", "")
        flip = pose.endswith("!"); pose = pose.rstrip("!")
        rot = 0
        if ":" in pose:
            kind, who = pose.split(":")
            if kind == "walk": name = (who + ("_w1" if int(T * 6) % 2 else "_w2")) if moving else who + "_s"; flip = flip or (moving and x1 < x0)
            elif kind == "run": name = ("cap_run1" if int(T * 8) % 2 else "cap_run2") if moving else "cap_stand"; flip = flip or (moving and x1 < x0)
            elif kind == "tum": name = who; rot = [90, 180, 270, 0][int(T * 10) % 4]
            elif kind == "lie": name = who; rot = 90 if not flip else -90; y += 12
            elif kind == "fly": name = who; y += 0 if not self.sway else round(math.sin(T * 5) * 2)
            elif kind in ("dust1", "dust2", "dust3"): name = who        # 사라지는 단계 (정지 단계 3개)
            else: name = who
        else: name = pose
        ph = (hash(name) % 7) * 0.9 + keys[0][1] * 0.05
        im = L3.img(name); w0, h0 = im.size
        bx, by = x, y
        if w0 == 50 and h0 == 50: bx, by = x - 5, y - 10; sc = 1.2
        else: sc = 1.0
        if not rot and self.sway:
            by += round(math.sin(T * 2 * math.pi * 0.9 + ph) * 1.2); bx += round(math.sin(T * 2 * math.pi * 0.35 + ph * 1.7) * 1.4)
        if ":" in pose and pose.split(":")[0].startswith("dust"):
            self.dust(cv, d, name, x, y, flip, int(pose.split(":")[0][-1]), T); return
        L3.stamp(cv, name, x, y, flip, rot, live=(T, ph) if (not rot and self.sway) else None)
        if rot: return
        a = (np.asarray(L3._big.get(name, im)).astype(int)[..., 3] > 0) if sc != 1 else (np.asarray(im)[..., 3] > 0)
        ys, xs = np.nonzero(a)
        if len(xs):
            W0 = a.shape[1]; lx0, lx1 = (W0 - 1 - xs.max(), W0 - 1 - xs.min()) if flip else (xs.min(), xs.max())
            self._boxes.append((name, bx + lx0, by + ys.min(), bx + lx1, by + ys.max()))
        # 입모양 (말하는 자세, 또는 "~")
        if (talk or name.endswith("_t")) and self.mouth(T) > 0:
            lvl = self.mouth(T)
            mt = next((v for k_, v in MOUTH.items() if name.startswith(k_)), None)
            if mt: mx, my, mw = mt
            else: mx, my, mw = 23 * sc, 19.5 * sc, 4
            mx = (a.shape[1] - mx - mw) if flip else mx
            ax, ay = round(bx + mx), round(by + my)
            if lvl == 1: d.rectangle((ax, ay, ax + mw - 1, ay + 1), fill=L3.C("k"))
            else: d.rectangle((ax, ay - 1, ax + mw - 1, ay + 2), fill=L3.C("k")); d.rectangle((ax + 1, ay + 1, ax + mw - 2, ay + 2), fill=L3.C("R"))

    def dust(self, cv, d, name, x, y, flip, stage, T):
        """반짝이 가루가 되어 사라지는 단계: 1=조금 흐려지고 가루, 2=반쯤, 3=가루만. 단계마다 정지 그림(모양이 이어서 변하지 않음)."""
        im = L3.img(name)
        if im.size == (50, 50): im = im.resize((60, 60), Image.NEAREST); x -= 5; y -= 10
        if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
        a = np.asarray(im).copy(); keep = {1: 0.75, 2: 0.4, 3: 0.0}[stage]
        h = a.shape[0]; cut = int(h * (1 - keep))                    # 위에서부터 사라짐 (단계마다 고정)
        a[:cut, :, 3] = 0; a[cut:, :, 3] = (a[cut:, :, 3] * (0.85 if stage == 1 else 0.6)).astype(np.uint8)
        cv.alpha_composite(Image.fromarray(a), (int(round(x)), int(round(y))))
        w = a.shape[1]
        for j in range(18 + stage * 6):                               # 위로 날아가는 반짝이 (모양은 그대로, 위치만 천천히)
            px = x + (j * 7) % w + ((T * 6 + j * 3) % 10); py = y + cut - ((T * 10 + j * 5) % (cut + 12)) + 4
            d.point((round(px), round(py)), fill=L3.C("f" if j % 3 else "o"))

    # ---- 한 프레임 (출력 크기)
    def framing(self, ci, T):
        if ci not in self.frames: return None
        c = self.cuts[ci]; cur = None
        for word, z, cx, cy in self.frames[ci]:
            at = c["a"] if word is None else next(x[1] for x in c["s"] if x[3].startswith(word))
            if T + 1e-6 >= at: cur = (z, cx, cy)
        return cur
    def art(self, T, w, h):
        sm = self.small(T); ci = self.cut_at(T); fr = self.framing(ci, T)
        if fr and fr[0] != 1.0:
            z, cx, cy = fr; cw, ch = 192 / z, 108 / z
            x0 = min(max(cx - cw / 2, 0), 192 - cw); y0 = min(max(cy - ch / 2, 0), 108 - ch)
            sm = sm.crop((round(x0), round(y0), round(x0 + cw), round(y0 + ch)))
        return sm.resize((w, h), Image.NEAREST)

    def overlays(self):
        W, H = self.size(); s = W / (1920 if self.layout == "long" else 1080)
        self._ov = {"head": None, "subs": {}, "foot": None}
        if self.layout == "long":
            L = make_short.LAYOUTS["long"]
            make_short.W, make_short.H, make_short.SUB_SIZE, make_short.SUB_BOX = L["W"], L["H"], L["SUB_SIZE"], L["SUB_BOX"]
            tmp = tempfile.mkdtemp(); p = os.path.join(tmp, "h.png"); make_short.header_png({"layout": "long", "footer": self.label}, p)
            self._ov["head"] = Image.open(p).convert("RGBA")
            if self.logo: self._ov["head"].alpha_composite(logo_badge(), (1920 - logo_badge().width - 36, 26))
            for i, x in enumerate(self.S):
                q = os.path.join(tmp, f"s{i}.png"); make_short.subtitle_png(x[3], q); self._ov["subs"][i] = Image.open(q).convert("RGBA")
            if s != 1:
                self._ov["head"] = self._ov["head"].resize((W, H), Image.BILINEAR)
                self._ov["subs"] = {i: im.resize((round(im.width * s), round(im.height * s)), Image.BILINEAR) for i, im in self._ov["subs"].items()}
        else:
            img = Image.new("RGBA", (1080, 340), (0, 0, 0, 0)); d = ImageDraw.Draw(img); y = 0
            for size, parts in self.title:
                f = F(size); x = (1080 - sum(f.getlength(p) for p, _ in parts)) / 2
                for p, c in parts: d.text((x, y), p, font=f, fill=c, stroke_width=9, stroke_fill="#000000"); x += f.getlength(p)
                y += size + 18
            self._ov["head"] = img
            foot = Image.new("RGBA", (1080, 60), (0, 0, 0, 0))
            ImageDraw.Draw(foot).text((540, 30), self.label, font=F(36, "NanumGothic-ExtraBold.ttf"), fill="#bbbbbb", stroke_width=4, stroke_fill="#000000", anchor="mm")
            self._ov["foot"] = foot
            for i, x in enumerate(self.S): self._ov["subs"][i] = self.short_sub(x[3])
            if s != 1:
                for k in ("head", "foot"): self._ov[k] = self._ov[k].resize((round(self._ov[k].width * s), round(self._ov[k].height * s)), Image.BILINEAR)
                self._ov["subs"] = {i: im.resize((round(im.width * s), round(im.height * s)), Image.BILINEAR) for i, im in self._ov["subs"].items()}

    def short_sub(self, text):
        f = F(68); marks = []
        for kw in self.keywords:
            for m in re.finditer(re.escape(kw), text):
                if not any(a < m.end() and m.start() < b for a, b in marks): marks.append((m.start(), m.end()))
        marks.sort(); runs, pos = [], 0
        for i, (a, b) in enumerate(marks):
            if a > pos: runs.append((text[pos:a], "#FFFFFF"))
            runs.append((text[a:b], YEL if i % 2 == 0 else ORG)); pos = b
        if pos < len(text): runs.append((text[pos:], "#FFFFFF"))
        words = [(wd, c) for t, c in runs for wd in re.split(r"(\s+)", t) if wd]
        lines, cur, cw = [], [], 0
        for wd, c in words:
            w = f.getlength(wd)
            if cw + w > 980 and cur and not wd.isspace(): lines.append(cur); cur, cw = [], 0
            if wd.isspace() and not cur: continue
            cur.append((wd, c)); cw += w
        if cur: lines.append(cur)
        img = Image.new("RGBA", (1080, 88 * len(lines) + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
        for li, ln in enumerate(lines):
            x = (1080 - sum(f.getlength(wd) for wd, _ in ln)) / 2
            for wd, c in ln: d.text((x, 10 + li * 88), wd, font=f, fill=c, stroke_width=8, stroke_fill="#000000"); x += f.getlength(wd)
        return img

    def frame(self, T):
        W, H = self.size(); s = W / (1920 if self.layout == "long" else 1080)
        if not hasattr(self, "_ov"): self.overlays()
        if self.layout == "long":
            big = self.art(T, W, H).convert("RGBA"); big.alpha_composite(self._ov["head"])
            for i, x in enumerate(self.S):
                if x[1] <= T < x[2]: big.alpha_composite(self._ov["subs"][i], (0, round((make_short.LAYOUTS["long"]["SUB_Y"] - 150) * s))); break
            return big.convert("RGB")
        # 쇼츠: 제목(SAFE_TOP 아래) / 그림 / 자막 — 모두 SAFE_TOP~SAFE_BOTTOM 안
        fr = Image.new("RGBA", (W, H), "#000000")
        art_y, art_h = round(640 * s), round(607 * s)
        sm_art = self.art(T, W, art_h)
        top = np.asarray(sm_art)[0:2].reshape(-1, 3).mean(0); bot = np.asarray(sm_art)[-2:].reshape(-1, 3).mean(0)
        band = np.zeros((round(700 * s), W, 3), np.float32); oy = round(46 * s)                       # 그림 위아래를 장면 색으로 이어 칠함
        band[:oy] = top * np.clip(np.arange(oy) / max(1, oy), 0, 1)[:, None, None]
        nb = band.shape[0] - oy - art_h; band[oy + art_h:] = bot * np.clip(1 - np.arange(nb) / max(1, nb), 0, 1)[:, None, None]
        b = Image.fromarray(band.astype(np.uint8)); b.paste(sm_art, (0, oy)); fr.paste(b, (0, art_y - oy))
        hy = SAFE_TOP * s - (1 - min(1, T / 0.4)) ** 3 * 120 * s                                # 제목은 처음에 살짝 내려와 SAFE_TOP 에 멈춘다
        fr.alpha_composite(self._ov["head"], (0, round(hy)))
        for i, x in enumerate(self.S):
            if x[1] <= T < x[2]:
                im = self._ov["subs"][i]; kk = (T - x[1]) / 0.15
                if kk < 1:
                    sc = 1 + 0.12 * math.sin(math.pi * kk); im = im.resize((round(im.width * sc), round(im.height * sc)), Image.BILINEAR)
                cy = min(1390 * s, SAFE_BOTTOM * s - im.height / 2 - 6 * s)
                fr.alpha_composite(im, (round(W / 2 - im.width / 2), round(cy - im.height / 2))); break
        fr.alpha_composite(self._ov["foot"], (0, round(1520 * s)))
        return fr.convert("RGB")

    # ---- 컷 단위 렌더 + 캐시
    def cut_key(self, ci):
        c = self.cuts[ci]
        blob = json.dumps([ENGINE_VERSION, self.layout, self.preview, round(c["a"], 3), round(c["b"], 3), [x[3] for x in c["s"]], repr(self.specs[ci]),
                           repr(self.frames.get(ci)), self.title, self.label, self.keywords] + ([self.rev, self.sway, self.logo] if self.rev else []), ensure_ascii=False)
        return hashlib.sha1(blob.encode()).hexdigest()[:16]
    def seg_path(self, ci):
        d = os.path.join(self.rec, ".segcache", f"{self.layout}{'_pv' if self.preview else ''}"); os.makedirs(d, exist_ok=True)
        return os.path.join(d, f"{ci:03d}_{self.cut_key(ci)}.mp4")
    def render_cut(self, ci):
        p = self.seg_path(ci)
        if os.path.exists(p): return ci, False
        c = self.cuts[ci]; f0, f1 = round(c["a"] * FPS), round(c["b"] * FPS); W, H = self.size()
        tmp = p + ".tmp.mp4"
        pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                               "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-pix_fmt", "yuv420p", "-g", "60", tmp], stdin=subprocess.PIPE)
        for fi in range(f0, f1): pr.stdin.write(self.frame(fi / FPS).tobytes())
        pr.stdin.close(); pr.wait(); os.replace(tmp, p)
        return ci, True

    def mix_audio(self, path):
        def load(p, extra=()):
            tmp = tempfile.mktemp(suffix=".wav")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *extra, "-i", p, "-ac", "1", "-ar", str(SR), "-t", f"{self.dur:.3f}", tmp], check=True)
            with wave.open(tmp) as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
            os.remove(tmp); return a
        voice = load(self.voice); n = len(voice)
        bgm = load(A.BGM, ("-stream_loop", "-1")); bgm = np.pad(bgm, (0, max(0, n - len(bgm))))[:n]
        sfx = np.zeros(n)
        for c, sp in zip(self.cuts, self.specs):
            for t, kind in sp["sfx"]:
                fn, g = A.SFX[kind]; s = fn() * g; i = int((c["a"] + t * (c["b"] - c["a"])) * SR); sfx[i:i + len(s)] += s[: n - i]
        blk = SR // 100; nb = n // blk
        on = np.sqrt(np.mean(voice[: nb * blk].reshape(nb, blk) ** 2, axis=1)) > 0.012
        gg = np.ones(nb); cur = 1.0
        for i in range(nb):
            tgt = 10 ** (-12 / 20) if on[i] else 1.0; cur += (tgt - cur) * (0.5 if tgt < cur else 0.04); gg[i] = cur
        gain = np.interp(np.arange(n), np.arange(nb) * blk + blk / 2, gg)
        out = voice / np.max(np.abs(voice)) * 0.9 + (bgm * 0.22 + sfx * 0.5) * gain * 0.5
        out = np.tanh(out * 1.05) / np.tanh(1.05); out *= 10 ** (-1.8 / 20) / np.max(np.abs(out))
        with wave.open(path, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())

    def render(self, procs=4):
        assert len(self.specs) == len(self.cuts), (len(self.specs), len(self.cuts))
        import time; t0 = time.time()
        with Pool(procs) as pool: done = pool.map(self.render_cut, range(len(self.cuts)))
        new = sum(1 for _, x in done if x)
        tmpd = tempfile.mkdtemp(); lst = os.path.join(tmpd, "l.txt")
        open(lst, "w").write("".join(f"file '{self.seg_path(i)}'\n" for i in range(len(self.cuts))))
        video = os.path.join(tmpd, "v.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", video], check=True)
        mix = os.path.join(tmpd, "a.wav"); self.mix_audio(mix)
        out = self.out if not self.preview else self.out.replace(".mp4", "_미리보기.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", mix, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                        "-movflags", "+faststart", "-t", f"{self.dur:.3f}", out], check=True)
        return out, new, len(self.cuts), round(time.time() - t0, 1)

    # ---- 검사
    def measure(self):
        prev = None; ch = []; overl = []
        for i in range(int(self.dur * 4)):
            T = i / 4; W, H = (480, 270) if self.layout == "long" else (270, 480)
            sm = self.small(T); boxes = list(self._boxes)
            a = np.asarray(sm.resize((480, 270), Image.BOX).convert("RGB")).astype(int)
            if prev is not None: ch.append((np.abs(a - prev).max(axis=2) > 10).mean())
            prev = a
            for p in range(len(boxes)):
                for q in range(p + 1, len(boxes)):
                    A_, B_ = boxes[p], boxes[q]
                    if min(A_[3], B_[3]) - max(A_[1], B_[1]) > 0 and min(A_[4], B_[4]) - max(A_[2], B_[2]) > 0: overl.append((T, A_[0], B_[0]))
        ch = np.array(ch); low = ch < 0.004; runs = []; st = None
        for i, v in enumerate(low):
            if v and st is None: st = i
            if (not v or i == len(low) - 1) and st is not None: runs.append(((st + 1) / 4, (i - st + (1 if v else 0)) / 4)); st = None
        win = np.convolve(ch, np.ones(20) / 20, "valid"); L = [c["b"] - c["a"] for c in self.cuts]
        return {"still>=2s": len([r for r in runs if r[1] >= 2]), "still_total_s": round(low.sum() / 4, 1), "low_5s_windows": int((win < 0.002).sum()),
                "cuts": len(self.cuts), "cut_avg": round(sum(L) / len(L), 2), "cut_max": round(max(L), 2), "cuts_over_15s": sum(1 for x in L if x > 15),
                "overlap_frames": len(overl), "overlap_examples": overl[:6]}

def logo_badge(scale=1.0):
    """'엉뚱한 동화극장' 로고 배지 (보라 띠 + 노란 테두리 + 별)."""
    f = F(round(50 * scale)); txt = "엉뚱한 동화극장"; tw = f.getlength(txt); w, h = int(tw + 150 * scale), round(78 * scale)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((2, 2, w - 3, h - 3), radius=h // 2 - 3, fill="#3B1C7A", outline="#FFE033", width=max(2, round(5 * scale)))
    for cx in (h / 2 + 1, w - h / 2 - 1):
        pts = [(cx + (22 * scale if k % 2 == 0 else 9 * scale) * math.sin(k * math.pi / 5), h / 2 - (22 * scale if k % 2 == 0 else 9 * scale) * math.cos(k * math.pi / 5)) for k in range(10)]
        d.polygon(pts, fill="#FFE033")
    d.text((w / 2, h / 2 + 2), txt, font=f, fill="#FFFFFF", stroke_width=max(2, round(4 * scale)), stroke_fill="#1a0a3d", anchor="mm")
    return im

def still_from_video(path):
    """사용자와 같은 방법: ffmpeg fps=4, 480x270 으로 줄여 연속 프레임 변화."""
    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", path], capture_output=True, text=True).stdout.strip().split(",")
    w, h = (480, 270) if int(probe[0]) > int(probe[1]) else (270, 480)
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-vf", f"fps=4,scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3).astype(np.int16)
    ch = (np.abs(np.diff(fr, axis=0)).max(axis=3) > 10).mean(axis=(1, 2)); low = ch < 0.004
    runs = []; st = None
    for i, v in enumerate(low):
        if v and st is None: st = i
        if (not v or i == len(low) - 1) and st is not None: runs.append(((st + 1) / 4, (i - st + (1 if v else 0)) / 4)); st = None
    win = np.convolve(ch, np.ones(20) / 20, "valid")
    return {"still>=2s": len([r for r in runs if r[1] >= 2]), "still_total_s": round(low.sum() / 4, 1), "low_5s_windows": int((win < 0.002).sum())}

def main(ep):
    a = sys.argv
    if "--preview" in a: ep.preview = True
    if "--list" in a:
        for i, c in enumerate(ep.cuts): print(i, round(c["a"], 2), round(c["b"] - c["a"], 2), ep.specs[i]["bg"] if i < len(ep.specs) else "-", " | ".join(s[3][:22] for s in c["s"]))
        print(len(ep.cuts), "cuts", len(ep.specs), "specs"); return
    if "--measure" in a: print(json.dumps(ep.measure(), ensure_ascii=False)); return
    if "--frames" in a:
        od = os.environ.get("OUTDIR", "."); os.makedirs(od, exist_ok=True)
        for t in a[a.index("--frames") + 1:]: ep.frame(float(t)).save(os.path.join(od, f"f_{t}.png"))
        return
    print(json.dumps(ep.render(), ensure_ascii=False))
