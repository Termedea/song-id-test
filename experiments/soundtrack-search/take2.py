import random, statistics
from match import load_track, match
tr = load_track("abandoned_notes.json")
p = [86,84,81,84,83,79,81,79,74,76,77,72,74,76,79,77,72,74,81,79,77,76]
l = [.5,.5,2.5,.5,.5,2,.5,.5,1,1,1,4.5,1,1,1,1.5,.5,1,1,1,1,1]
s, info = match(tr, p, l)
print(f"Natural take: {s:.1f} / {len(p)} = {s/len(p)*100:.0f}%  (transpose {info[0]}, unit {info[1]}s, {info[2]}s-{info[3]}s)")
random.seed(3); xs=[]
for _ in range(100):
    q=[p[0]]
    for _ in range(len(p)-1): q.append(q[-1]+random.choice([-5,-4,-3,-2,-1,0,1,2,3,4,5,7]))
    xs.append(match(tr,q,l)[0]/len(p)*100)
print(f"Random 22-note melodies with the same rhythm: typical {statistics.median(xs):.0f}%, best {max(xs):.0f}% of 100")
