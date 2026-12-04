import random, subprocess, os, warnings
warnings.filterwarnings("ignore")
from music21 import corpus, instrument, stream
random.seed(5)
def pianoize(s):
    s = s.toSoundingPitch()
    for p in s.parts:
        for i in list(p.recurse().getElementsByClass(instrument.Instrument)): i.activeSite.remove(i)
        p.insert(0, instrument.Piano())
    return s
def render(works, name):
    mids = []
    for k, w in enumerate(works):
        s = pianoize(corpus.parse(w))
        f = f"decoys/{name}_{k}.mid"; s.write("midi", fp=f); mids.append(f)
    wavs = []
    for f in mids:
        w = f[:-4] + ".wav"
        subprocess.run(["fluidsynth", "-ni", "-q", "-g", "0.8", "-r", "22050", "-F", w, "/usr/share/sounds/sf2/FluidR3_GM.sf2", f], check=True, capture_output=True)
        wavs.append(w)
    lst = f"decoys/{name}.txt"; open(lst, "w").write("".join(f"file '{os.path.basename(w)}'\n" for w in wavs))
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-t", "220", "-ac", "1", f"decoys/{name}.track.wav"], check=True)
    for f in mids + wavs + [lst]: os.remove(f)
    print("made", name)

def paths(c, ext=(".mxl", ".xml")):
    return [str(p) for p in corpus.getComposer(c) if str(p).endswith(ext)]
bach = random.sample(paths("bach"), 28)
for i in range(7): render(bach[i*4:(i+1)*4], f"bach_chorales_{i+1}")
for c in ["mozart", "haydn", "beethoven"]:
    for k, p in enumerate(paths(c)[:4]):
        try: render([p], f"{c}_{k+1}")
        except Exception as e: print("skip", c, k, e)
for c in ["joplin", "handel", "schubert", "verdi", "corelli", "cpebach", "schoenberg"]:
    try: render(paths(c)[:2], c)
    except Exception as e: print("skip", c, e)
mad = random.sample(paths("monteverdi", (".mxl",)), 8)
render(mad[:4], "monteverdi_1"); render(mad[4:], "monteverdi_2")
