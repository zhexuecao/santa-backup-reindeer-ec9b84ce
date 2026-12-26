import os

LINE = "Meet Standby, Santa's backup reindeer — nose glowing dimly on standby since 1939, just in case Rudolph calls in sick."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
