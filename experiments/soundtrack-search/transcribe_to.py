import sys, json, glob, os, logging
logging.disable(logging.WARNING)
from basic_pitch.inference import predict, Model
from basic_pitch import ICASSP_2022_MODEL_PATH
model = Model(ICASSP_2022_MODEL_PATH)
OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)
for w in [w for w in sorted(glob.glob(sys.argv[1])) if not os.path.exists(f"{OUT}/" + os.path.basename(w).replace(".track.wav", "") + ".json")]:
    name = os.path.basename(w).replace(".track.wav", "")
    _, _, notes = predict(w, model)
    out = sorted([{"s": float(s), "e": float(e), "m": int(m), "v": float(a)} for s, e, m, a, *_ in notes], key=lambda n: n["s"])
    json.dump(out, open(f"{OUT}/{name}.json", "w")); print(name, len(out), flush=True)
