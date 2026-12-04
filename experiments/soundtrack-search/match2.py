"""Stricter matcher: top-of-texture notes count more, and rhythm fit is scored, not just allowed."""
import json, bisect, math
from collections import defaultdict

TOP_WIN = 0.06      # seconds: notes starting this close together form one "onset"
SKIP_PEN = 0.6
MAX_SKIP = 2
TOL = (0.6, 1.6)
INNER = 0.5         # credit for a note that isn't the highest sounding note
RHY = 0.5           # how much a rhythm that's at the edge of tolerance costs (fraction of a note)

def load_track(path):
    notes = [n for n in json.load(open(path)) if n["v"] >= 0.2]
    notes.sort(key=lambda n: n["s"])
    by_pitch = defaultdict(list)
    for i, n in enumerate(notes):
        # highest note sounding at this note's onset (notes still held, or starting together)
        top = True
        for j in range(max(0, i - 40), min(len(notes), i + 40)):
            o = notes[j]
            if o["m"] > n["m"] and o["s"] <= n["s"] + TOP_WIN and o["e"] > n["s"] + 0.02:
                top = False; break
        by_pitch[n["m"]].append((n["s"], 1.0 if top else INNER))
    for p in by_pitch: by_pitch[p].sort()
    return by_pitch

def match(by_pitch, pitches, lens):
    q_on, t = [], 0.0
    for l in lens: q_on.append(t); t += l
    n = len(pitches); best = (-1e9, None); lt = math.log(TOL[1])
    for T in range(-24, 25):
        cand = [by_pitch.get(p + T, []) for p in pitches]
        if sum(1 for c in cand if c) < n * 0.5: continue
        for k in range(16):
            unit = 0.12 * (1.15 ** k)
            dp = [None] * n
            for i in range(n):
                cur = []
                for t, w in cand[i]:
                    sc, st = w - SKIP_PEN * i, t
                    for back in range(1, MAX_SKIP + 2):
                        j = i - back
                        if j < 0 or not dp[j]: continue
                        exp = (q_on[i] - q_on[j]) * unit
                        lo, hi = t - exp * TOL[1], t - exp * TOL[0]
                        times, scores, starts = dp[j]
                        a = bisect.bisect_left(times, lo); b = bisect.bisect_right(times, hi)
                        for x in range(a, b):
                            err = abs(math.log((t - times[x]) / exp)) / lt
                            s2 = scores[x] + w - RHY * err - SKIP_PEN * (back - 1)
                            if s2 > sc: sc, st = s2, starts[x]
                    cur.append((t, sc, st))
                cur.sort()
                dp[i] = ([c[0] for c in cur], [c[1] for c in cur], [c[2] for c in cur]) if cur else None
            for i in range(n):
                if not dp[i]: continue
                tail = SKIP_PEN * (n - 1 - i)
                for t, sc, st in zip(*dp[i]):
                    if sc - tail > best[0]: best = (sc - tail, (T, round(unit, 3), round(st, 1), round(t, 1)))
    return best
