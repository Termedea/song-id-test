import random, statistics
from match import load_track, match
tr = load_track("abandoned_notes.json")
take = ([74,72,69,72,71,67,69,67,62,64,65,60,62,64,67,65,60,62,62,69,67,65,64],
        [1,1,3.5,1,1,3.5,1,1,2,1.5,1.5,6.5,1.5,1.5,1.5,2.5,1,0.5,1.5,1.5,1.5,1.5,1])
others = {
 "Gubben Noak":   ([60,60,60,64,62,62,62,65,64,64,62,62,60], [1,1,1,1,1,1,1,1,1,1,1,1,2]),
 "Ode to Joy":    ([64,64,65,67,67,65,64,62,60,60,62,64,64,62,62], [1,1,1,1,1,1,1,1,1,1,1,1,1.5,0.5,2]),
 "Clair Obscur take": ([63,65,65,70,68,67,72,63,67,65,63,65,65,65,67,65,67,63,62],
                       [4,1,5.5,4,1.5,5.5,2,1.5,1,1,1,2,1,1,1,1,2.5,2.5,3.5]),
}
print(f"Your take (23 notes): {match(tr,*take)[0]:.1f} / 23")
for k,(p,l) in others.items(): print(f"{k} ({len(p)} notes): {match(tr,p,l)[0]:.1f} / {len(p)}")

random.seed(1)
p0, l0 = take
ivs = [b-a for a,b in zip(p0,p0[1:])]
def from_ivs(iv): 
    p=[p0[0]]
    for d in iv: p.append(p[-1]+d)
    return p
shuf, walk = [], []
for _ in range(100):
    iv = ivs[:]; random.shuffle(iv); shuf.append(match(tr, from_ivs(iv), l0)[0])
    iv = [random.choice([-5,-4,-3,-2,-1,0,1,2,3,4,5,7]) for _ in ivs]; walk.append(match(tr, from_ivs(iv), l0)[0])
for name, xs in [("same intervals, shuffled order", shuf), ("random 23-note melodies", walk)]:
    print(f"{name}: median {statistics.median(xs):.1f}, best {max(xs):.1f} of 100 tries")
