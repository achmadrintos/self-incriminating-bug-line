import os

# One bug-report subject line, at most 200 characters; the reporter did it.
line = "BUG: Calendar still reminds me of my ex's birthday because Past Me set it to repeat yearly with the note 'never forget, coward'"
assert len(line) <= 200
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line + "\n")
