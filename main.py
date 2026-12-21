from pathlib import Path

EXCUSE_PARTS = [
    "I pushed it off at 6:12 while you were filming Biscuit,",
    "so he has an alibi, you owe him an apology,",
    "and the windowsill is mine.",
]


def render_excuse():
    # Timestamp first, apology second, territory last.
    return " ".join(part.strip() for part in EXCUSE_PARTS)


def write_entry():
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(render_excuse() + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
