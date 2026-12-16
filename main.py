import os

# Revised: give the printer a specific, knowing motive -- it has seen
# "final version" before and knows what happens four minutes later.
line = (
    "In my defence, I saw 'final version' on page one, knew you'd be back "
    "in four minutes with final_final, and jammed to save us both the suspense."
)

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
