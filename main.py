import os

LINE = (
    "I pushed it off at 6:12 while you were filming Biscuit, "
    "so he has an alibi, you owe him an apology, "
    "and the windowsill is mine."
)


def main():
    # One line, cat voice, not sorry: the dog takes the blame beat.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE.strip() + "\n")


if __name__ == "__main__":
    main()
