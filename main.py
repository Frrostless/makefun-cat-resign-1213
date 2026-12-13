import os

# Evolution after round 2: zoomies reframed as unpaid night security.
ENTRY = "Dear Human, I resign. For nine years I guarded this house at 3 a.m. and you called it \"zoomies.\" The new camera does it silently and gets a name. I have taken the sunbeam as severance. Do not follow. —Former head of security"
LIMIT = 280
assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
assert "zoomies" in ENTRY and "severance" in ENTRY and "3 a.m." in ENTRY

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w") as f:
    f.write(ENTRY)
os.chmod(path, 0o644)
