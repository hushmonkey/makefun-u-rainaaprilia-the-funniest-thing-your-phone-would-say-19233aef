import os

LINE = "You used my flashlight to look for your keys. They were in the hand holding me."

# phone-voice one-liner; champion of a 10-candidate blind self-play pairwise tournament (both orders)
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(LINE + "\n")
print(LINE)
