# SPDX-License-Identifier: MIT
"""Write the one-line excuse entry to /output/entry.txt."""
import os

LINE = (
    "I forgot it again, and the reset code rings my parents' landline, "
    "so Dad answers on ring three and reads it out like a weather report."
)


def main():
    # Sealed gate: one UTF-8 line, 1-140 characters.
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
