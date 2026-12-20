# One line, 173 of 200 characters: the early solo cake defense.
import os

LINE = (
    "I didn't forget your birthday; I remembered it so hard last "
    "Tuesday that I celebrated alone, ate a whole cake in your honor, "
    "and my brain filed the whole thing under 'done.'"
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
