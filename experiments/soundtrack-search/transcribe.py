import sys, json, logging
logging.disable(logging.WARNING)
from basic_pitch.inference import predict
from basic_pitch import ICASSP_2022_MODEL_PATH
_, _, notes = predict(sys.argv[1], ICASSP_2022_MODEL_PATH)
out = sorted([{"s": float(s), "e": float(e), "m": int(m), "v": float(a)} for s, e, m, a, *_ in notes], key=lambda n: n["s"])
json.dump(out, open(sys.argv[2], "w"))
print(len(out), "notes")
