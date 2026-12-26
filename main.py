import os

ENTRY = "I didn't die, I staged a protest: three weeks of 'I'll water you tomorrow' and even my roots filed for divorce."

assert "\n" not in ENTRY
assert len(ENTRY) <= 200

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
