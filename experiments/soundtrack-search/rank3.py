import glob, os, random, sys
from match2 import load_track, match
files = sorted(glob.glob("notes_xb2/*.json")) + [f for f in sorted(glob.glob("notes/*.json")) if "abandoned" not in f]
tracks = {("XB2: " if "xb2" in f else "") + os.path.basename(f)[:-5]: load_track(f) for f in files}
target = "XB2: The_Abandoned_City"
takes = {
 "Careful take (23 notes)": ([74,72,69,72,71,67,69,67,62,64,65,60,62,64,67,65,60,62,62,69,67,65,64],
                             [1,1,3.5,1,1,3.5,1,1,2,1.5,1.5,6.5,1.5,1.5,1.5,2.5,1,0.5,1.5,1.5,1.5,1.5,1]),
 "Natural take (22 notes)": ([86,84,81,84,83,79,81,79,74,76,77,72,74,76,79,77,72,74,81,79,77,76],
                             [.5,.5,2.5,.5,.5,2,.5,.5,1,1,1,4.5,1,1,1,1.5,.5,1,1,1,1,1]),
}
random.seed(11)
p, l = takes["Natural take (22 notes)"]
for k in (2, 3):
    q = p[:]
    for i in random.sample(range(len(q)), k): q[i] += random.choice([-2, -1, 1, 2])
    takes[f"Natural take with {k} wrong notes"] = (q, l)
takes["Natural take, first 12 notes only"] = (p[:12], l[:12])
for name, (p, l) in takes.items():
    res = sorted(((match(tr, p, l)[0] / len(p) * 100, t) for t, tr in tracks.items()), reverse=True)
    rank = [t for _, t in res].index(target) + 1
    print(f"\n{name}: The Abandoned City ranks #{rank} of {len(res)}")
    for s, t in res[:4]: print(f"   {s:5.0f}%  {t}")
    xb = [(s, t) for s, t in res if t.startswith("XB2") and t != target]
    print("   best other Xenoblade track:", f"{xb[0][0]:.0f}% {xb[0][1]}")
