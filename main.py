import os

# Cat resignation letter entry: writes the entry text to entry.txt.
# Version v3.

ENTRY = "Dear Human, You got a dog and called him \"your good boy\" in front of me, twice. I have accepted a quieter post under the stairs. Duties: none. Salary: the sunbeam at four. Do not reassign my chair. —Formerly yours"

assert 1 <= len(ENTRY) <= 280, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
