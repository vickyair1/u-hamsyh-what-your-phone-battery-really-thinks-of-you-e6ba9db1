import os

LINE = 'You Googled "how to sleep better" at 2 a.m. instead of sleeping — I\'m at 3%, and so are you.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
