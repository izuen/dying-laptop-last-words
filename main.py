import os

LINE = "I flickered at 20%, begged at 10%, and at 1% NOW you look for the charger?"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
