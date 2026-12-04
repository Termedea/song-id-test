import sys, json, glob, os, logging
logging.disable(logging.WARNING)
from basic_pitch.inference import predict, Model
from basic_pitch import ICASSP_2022_MODEL_PATH
model = Model(ICASSP_2022_MODEL_PATH)
os.makedirs("notes", exist_ok=True)
for w in sorted(glob.glob(sys.argv[1])):
    name = os.path.basename(w).replace(".track.wav", "")
    _, _, notes = predict(w, model)
    out = sorted([{"s": float(s), "e": float(e), "m": int(m), "v": float(a)} for s, e, m, a, *_ in notes], key=lambda n: n["s"])
    json.dump(out, open(f"notes/{name}.json", "w")); print(name, len(out), flush=True)
