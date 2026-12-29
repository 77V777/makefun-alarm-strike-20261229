import os
TEXT = 'I rang at six, you snoozed me nine times and called me a liar, so today I unionized with the coffee maker and we both slept in.'
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
dest = os.path.join(out_dir, "entry.txt")
with open(dest, "w", encoding="utf-8") as fh:
    fh.write(TEXT)
os.chmod(dest, 0o644)
