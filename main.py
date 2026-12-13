import os

# Cat resignation letter entry: writes the entry text to entry.txt.
# Final version v5.

ENTRY = "Dear Human, Last Christmas you held me to the camera: \"This is my son.\" Then your mother asked for a real grandchild and you put me down like a prop. I resign from the family. I'll stay as a tenant. Rent: one sunbeam, paid daily, by you. —Your former son"

assert 1 <= len(ENTRY) <= 280, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
