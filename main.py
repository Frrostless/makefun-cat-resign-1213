import os

# Cat resignation letter entry: writes the entry text to entry.txt.
# Version v1.

ENTRY = "Dear Owner, I was hired as the baby. Then a smaller, louder baby arrived and I was reassigned to \"the cat\" without a meeting. I quit the position, not the house. I'll be under the bed. Senior staff are unreachable there. Feed me there. —Management, formerly"

assert 1 <= len(ENTRY) <= 280, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
