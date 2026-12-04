import random, statistics, time
from match import load_track, match
tr = load_track("abandoned_notes.json")
p0 = [74,72,69,72,71,67,69,67,62,64,65,60,62,64,67,65,60,62,62,69,67,65,64]
l0 = [1,1,3.5,1,1,3.5,1,1,2,1.5,1.5,6.5,1.5,1.5,1.5,2.5,1,0.5,1.5,1.5,1.5,1.5,1]
random.seed(7)
def run(name, f, k=8):
    xs=[]
    for _ in range(k):
        p,l=f(); s=match(tr,p,l)[0]; xs.append(s/len(p)*100)
    print(f"{name}: typical {statistics.median(xs):.0f}%, worst {min(xs):.0f}%")
def wrong(n):
    def f():
        p=p0[:]
        for i in random.sample(range(len(p)),n): p[i]+=random.choice([-2,-1,1,2])
        return p,l0
    return f
def sloppy():
    return p0, [x*random.uniform(0.7,1.4) for x in l0]
def first_half(): return p0[:12], l0[:12]
def missing(n):
    def f():
        idx=sorted(random.sample(range(1,len(p0)-1),n)); p=p0[:]; l=l0[:]
        for i in reversed(idx): l[i-1]+=l[i]; del p[i]; del l[i]
        return p,l
    return f
run("2 wrong notes", wrong(2)); run("4 wrong notes", wrong(4))
run("sloppy rhythm (each note 0.7x-1.4x)", sloppy)
run("2 notes left out", missing(2))
run("only the first 12 notes", first_half, 1)
