"""12편 비명 전수 검사 (9편 scream_scan_12.py 와 같고, 고음 기준만 250Hz): 녹음 전체에서 세 가지를 찾는다 (렌더 전 원본·렌더 후 영상 소리 둘 다 같은 기준).
  1) high250 : 250Hz 이상 고음이 0.12초 이상 + 평소 말소리보다 +8dB 이상 큰 곳 (비명은 높고 크다)
  2) jump    : 갑자기 커짐 — 저장소에서 귀로 맞춘 기준 두 가지: 40ms 창이 평소 말소리보다 +16dB 이상 0.08초 이상(check_scream),
               0.2초 창이 +14.3dB 이상(check_loud). (40ms +12dB 는 보통 강세 음절도 걸려서 쓰지 않는다)
  3) excl    : 대본의 느낌표 감탄사(펑! 하하하! 아! 등)가 나오는 시간대에서 평소보다 +11dB 이상 / 300Hz 이상 피크
check_scream.py·check_loud.py 결과도 함께 보여 준다. 걸린 것이 하나도 없으면 exit 0.
usage: python3 scripts/scream_scan_12.py <wav|mp4> <timeline.json> [--json out.json] [--offset 초(잘라 낸 쇼츠의 시작)]
       [--mix <렌더에 쓴 목소리 wav> (완성 영상 소리를 그 목소리 기준으로)] [--sfx sfx_times.json (효과음 시각: 그 자리 피크는 -sfx 로 따로 표시)]
"""
import sys, os, re, json, io, contextlib
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_scream as CS, check_loud as CL
from make_short import sentences

HIGH = 250                                  # 비명 고음 기준 (Hz)
EXCL = re.compile(r"(?:^|(?<=[\s,.?!]))(펑|쾅|쿵|와|아|으악|꺄|하하하|하하|깔깔|에잇|야|헉|앗|잠깐만요|번쩍)!")   # 낱말 하나로 된 감탄사만 ("그곳이야!" 같은 어미는 제외)

def scan(path, tl_path, offset=0.0, mix=False, sfx=(), voice=None):
    a = CS.load(path); f0, db = CS.analyze(a); t = np.arange(len(f0)) * 0.01 + 0.02 + offset
    tl = json.load(open(tl_path, encoding="utf-8"))
    if mix:      # 완성 영상 소리: 렌더에 쓴 목소리 파일(voice)과 프레임별로 맞대어 게인 차이를 재고, 사전 검사와 똑같은 기준(목소리의 평소 말소리)으로 잰다
        v = CS.load(voice); fv, dv = CS.analyze(v); dv = dv[int(offset * 100):][: len(db)]; n = min(len(dv), len(db))
        refv = float(np.median(dv[dv > -40])) if not offset else float(np.median(CS.analyze(CS.load(voice))[1][CS.analyze(CS.load(voice))[1] > -40]))
        m = dv[:n] > refv; gain = float(np.median(db[:n][m] - dv[:n][m])); ref = refv + gain
    else: ref = float(np.median(db[db > -40]))
    def who(tt):
        for sc in tl["scenes"]:
            for l in sc["lines"]:
                if l["start"] - 0.2 <= tt <= l["end"] + 0.2: return l
    hits = []
    def runs(mask, minlen):
        i = 0
        while i < len(mask):
            if mask[i]:
                j = i
                while j < len(mask) and mask[j:j + 3].any(): j += 1
                if j - i >= minlen: yield i, j
                i = j
            else: i += 1
    f0 = np.where(f0 >= 690, 0, f0)           # 690Hz 넘는 값은 ㅅ·ㅊ 같은 바람 소리의 잘못 잰 값 (찾는 범위 끝)
    for i, j in runs((f0 >= HIGH) & (db - ref >= 8), 12):
        hits.append(("high250", i, j))
    for i, j in runs(db - ref >= 16, 8): hits.append(("jump", i, j))
    for sc in tl["scenes"]:                    # 느낌표 감탄사: 문장 안 글자 위치 비율로 시간 추정, 앞뒤 0.5초
        for l in sc["lines"]:
            for m in EXCL.finditer(l["text"]):
                tt = l["start"] + (l["end"] - l["start"]) * m.start() / max(1, len(l["text"]))
                k0, k1 = int((tt - 0.6 - offset) * 100), int((tt + 0.6 - offset) * 100)
                if k1 <= 0 or k0 >= len(db): continue
                k0 = max(0, k0); seg = db[k0:k1]; pk = float(seg.max() - ref); hp = float(f0[k0:k1].max())
                bad = pk >= 11 or (hp >= HIGH and pk >= 8)
                hits.append(("excl" + ("" if bad else "-ok"), k0, k1, m.group(0), round(pk, 1), round(hp)))
    out = []
    for h in hits:
        kind, i, j = h[:3]; k = i + int(np.argmax(db[i:j])); l = who(t[k])
        r = dict(kind=kind, t0=round(float(t[i]), 2), t1=round(float(t[min(j, len(t) - 1)]), 2), peak_over_db=round(float(db[k] - ref), 1),
                 f0_max=round(float(f0[i:j].max())), voice=l["voice"] if l else "", text=(l["text"][:40] if l else ""))
        if kind.startswith("excl"): r["word"] = h[3]
        if sfx and min(abs(r["t0"] - x) for x in sfx) < 0.4: r["kind"] += "-sfx"     # 효과음(뽀옹·팅·쿵) 자리: 목소리 비명이 아님
        out.append(r)
    with contextlib.redirect_stdout(io.StringIO()) as buf:
        n_loud = CL.main(path, tl_path) if not (offset or mix) else 0     # 두 옛 검사는 목소리만 있는 녹음용 기준
    cs = CS.main(path, tl_path)["hits"] if not (offset or mix) else []
    for x in buf.getvalue().strip().splitlines()[:-1]:      # check_loud(0.2초 +14.3dB) 결과도 문제로 센다
        m, sec = x.split()[0].split(":"); tt = int(m) * 60 + float(sec); k = int((tt - offset) * 100)
        out.append(dict(kind="jump", t0=round(tt, 2), t1=round(tt + 0.2, 2), peak_over_db=float(x.split()[1].strip("+dB")), f0_max=0, voice="", text="check_loud"))
    return dict(ref_db=round(ref, 1), hits=sorted(out, key=lambda r: r["t0"]), check_loud=buf.getvalue().strip().splitlines(),
                check_scream=[{k: (float(v) if isinstance(v, np.floating) else v) for k, v in h.items()} for h in cs])

if __name__ == "__main__":
    a = sys.argv; off = float(a[a.index("--offset") + 1]) if "--offset" in a else 0.0
    sfx = json.load(open(a[a.index("--sfx") + 1])) if "--sfx" in a else ()
    r = scan(a[1], a[2], off, mix="--mix" in a, sfx=sfx, voice=a[a.index("--mix") + 1] if "--mix" in a else None)
    bad = [h for h in r["hits"] if not (h["kind"].endswith("-ok") or h["kind"].endswith("-sfx"))]
    for h in r["hits"]: print(("!!" if h in bad else "  "), h)
    for x in r["check_loud"]: print("check_loud:", x)
    for x in r["check_scream"]: print("check_scream:", x)
    if "--json" in a: json.dump(r, open(a[a.index("--json") + 1], "w"), ensure_ascii=False, indent=1)
    print(f"ref {r['ref_db']} dB | 문제 {len(bad)} 곳 | 괜찮은 느낌표 {sum(h['kind'].endswith('-ok') for h in r['hits'])} 곳 | 효과음 자리 {sum(h['kind'].endswith('-sfx') for h in r['hits'])} 곳")
    sys.exit(1 if bad else 0)
