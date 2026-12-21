import os

ENTRY = "I snoozed it in my dream three times — dream-me even brushed his teeth, so I woke up tasting mint, convinced we were already up."

assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 characters, got {len(ENTRY)}"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
print(len(ENTRY))
