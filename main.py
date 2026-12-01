ENTRY = "My last words: that 3% warning was a lie. 47 unread messages die with me. Goodnight, cruel charger."

import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")