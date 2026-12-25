import os
# make.fun bounty u-bryanphan-funniest-one-line-world-prediction-for-183889e0 grader entrypoint
# stdlib only, deterministic, no network/randomness/clock
# stores the one-line prediction in a constant

PREDICTION = "By 2030, your car will refuse to start until you apologize for parking too close to the bollard last Tuesday."

# validate length bounds before writing anything
if not (1 <= len(PREDICTION.strip()) <= 180):
    raise ValueError("line length out of range")

# resolve / create the output directory
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)

# primary write: <out_dir>/entry.txt, line plus one trailing newline
primary_path = os.path.join(out_dir, "entry.txt")
with open(primary_path, "w", encoding="utf-8") as f:
    f.write(PREDICTION + "\n")

# best-effort duplicate write to /output/entry.txt when primary target differs
if os.path.abspath(primary_path) != "/output/entry.txt":
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(PREDICTION + "\n")
    except Exception:
        pass

# report result
print(primary_path)
print(PREDICTION)