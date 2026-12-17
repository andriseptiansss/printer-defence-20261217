import os

TEXT = "i didn't jam. i read page 1, saw the file was called final_v9_REAL, and i needed a minute. also check tray 2, half a biscuit's been in there since tuesday"
assert 1 <= len(TEXT) <= 200

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT), TEXT)
