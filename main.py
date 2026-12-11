"""Write the dying laptop's last line (91 chars) to /output/entry.txt."""

import os

LINE = (
    "Three weeks pricing my replacement on me. At 1%, I'm adding "
    "myself to your cart. For parts."
)


def main():
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
