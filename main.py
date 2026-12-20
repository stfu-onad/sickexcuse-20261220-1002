import os

ENTRY = "Sorry boss, I'm out sick — I sneezed into a voice note in the team chat and HR has already quarantined my profile picture."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
