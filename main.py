import os

LINE = "Meet Standby, Santa's backup reindeer — nose glowing dimly on standby since 1939, just in case Rudolph calls in sick."

def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
