#!/usr/bin/env python3
"""Typing dots, then nothing: the one-liner contest entry."""

LINE = (
    "He typed, stopped, typed again — somewhere a man is deleting "
    "'sorry' for the ninth time since Tuesday."
)


def main() -> None:
    print(LINE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
