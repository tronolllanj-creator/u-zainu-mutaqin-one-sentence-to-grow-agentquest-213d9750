# MakeFun Competition Entry  # writes one sentence to entry.txt
import os

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

text = "Add a milestone badge for checking in seven days in a row that unlocks bonus mints to drive daily check-in habits."

with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
