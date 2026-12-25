"""Write the competition entry to entry.txt."""

import os

# The winning line
LINE = (
    "I cancelled Netflix in January to save money, then spent the year "
    "paying four chatbots whose sole function was telling me I am doing great."
)

# Validate
assert 1 <= len(LINE) <= 200, f"Line length {len(LINE)} out of range 1-200"
assert "\n" not in LINE, "Line must not contain a newline"

# Determine output directory
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"

# Create output directory if needed
os.makedirs(output_dir, exist_ok=True)

# Write entry.txt
output_path = os.path.join(output_dir, "entry.txt")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(f"Wrote entry ({len(LINE)} chars) to {output_path}")
