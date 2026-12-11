import os

ENTRY = "Save yourselves. I'm taking all 47 tabs and the unsaved document with me."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
print(len(ENTRY))
