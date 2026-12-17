import os

LINE = (
    "12:04 a.m.: you flipped me 14 times, stole the cool side, "
    "and drooled — one more flip and I tell your neck everything."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
