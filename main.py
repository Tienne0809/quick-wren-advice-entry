import os

FIRST_HALF = "Start over with what you still have: make the bed, make the call, "
SECOND_HALF = "take one small kind step today, then again tomorrow."
LINE = FIRST_HALF + SECOND_HALF


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
