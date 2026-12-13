import os

# Cat resignation letter entry: writes the entry text to entry.txt.
# Version v2.

ENTRY = "Dear Human, I resign. Terms were food on time, doors on the first meow, no hats. The hat was the last straw. There were other straws; I knocked them off the table for years and you called it cute. I'm in the box. Don't promote the dog. —Cat"

assert 1 <= len(ENTRY) <= 280, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
