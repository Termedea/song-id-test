import json, sys, random, bisect, math
from collections import defaultdict

def load_track(path):
    notes = json.load(open(path))
    by_pitch = defaultdict(list)
    for n in notes:
        if n["v"] >= 0.2: by_pitch[n["m"]].append(n["s"])
    for p in by_pitch: by_pitch[p].sort()
    return by_pitch

def query_onsets(lens):
    t, out = 0.0, []
    for l in lens: out.append(t); t += l
    return out

SKIP_PEN = 0.6      # cost of a query note that isn't found
MAX_SKIP = 2        # consecutive query notes that may be missing
TOL = (0.6, 1.6)    # allowed ratio of actual gap to expected gap

def match(by_pitch, pitches, lens):
    q_on = query_onsets(lens); n = len(pitches)
    best = (-1e9, None)
    for T in range(-24, 25):
        cand = [by_pitch.get(p + T, []) for p in pitches]
        for k in range(16):
            unit = 0.12 * (1.15 ** k)            # seconds per rhythm unit: 0.12 .. ~0.98
            # dp[i] = list of (time, score, start_time) for query note i matched at that time
            dp = [None] * n
            for i in range(n):
                cur = []
                for t in cand[i]:
                    sc, st = 1.0 - SKIP_PEN * i, t   # start a match here (earlier notes skipped)
                    for back in range(1, MAX_SKIP + 2):
                        j = i - back
                        if j < 0 or not dp[j]: continue
                        exp = (q_on[i] - q_on[j]) * unit
                        lo, hi = t - exp * TOL[1], t - exp * TOL[0]
                        prev = dp[j]
                        a = bisect.bisect_left(prev[0], lo); b = bisect.bisect_right(prev[0], hi)
                        for x in range(a, b):
                            s2 = prev[1][x] + 1.0 - SKIP_PEN * (back - 1)
                            if s2 > sc: sc, st = s2, prev[2][x]
                    cur.append((t, sc, st))
                cur.sort()
                dp[i] = ([c[0] for c in cur], [c[1] for c in cur], [c[2] for c in cur]) if cur else None
            for i in range(n):
                if not dp[i]: continue
                tail = SKIP_PEN * (n - 1 - i)          # remaining query notes unmatched
                for t, sc, st in zip(*dp[i]):
                    if sc - tail > best[0]: best = (sc - tail, (T, round(unit, 3), round(st, 1), round(t, 1)))
    return best

if __name__ == "__main__":
    tr = load_track(sys.argv[1])
    Q = dict(
        abandoned=([74,72,69,72,71,67,69,67,62,64,65,60,62,64,67,65,60,62,62,69,67,65,64],
                   [1,1,3.5,1,1,3.5,1,1,2,1.5,1.5,6.5,1.5,1.5,1.5,2.5,1,0.5,1.5,1.5,1.5,1.5,1]),
    )
    p, l = Q["abandoned"]
    print("your take:", match(tr, p, l))
