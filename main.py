import os

# Cat resignation letter entry: writes the entry text to entry.txt.
# Version v4.

ENTRY = "Dear Human, I quit. At the vet you said, \"He's family,\" then asked if the cheaper treatment came in a smaller size. Family noticed. I'll keep the radiator and the good chair. You may visit both by appointment. —Your former dependent"

assert 1 <= len(ENTRY) <= 280, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
