#!/usr/bin/env python3
"""Write one ultra-polite office microwave rule to /output/entry.txt."""

import os

# Presumptive thanks keeps it warm; the punch lands on the final word.
TEXT = (
    "Dearest colleagues, heartfelt thanks for wiping up the microwave splatters: "
    "the next person's oatmeal would love to taste like oatmeal, not your Tuesday."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(TEXT)
    except OSError:
        # A read-only output location should not fail the entry.
        pass


if __name__ == "__main__":
    main()
