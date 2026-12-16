"""A one-line excuse for hitting snooze, pillow as witness."""

import os

EXCUSE = (
    "I didn't ignore the alarm; I negotiated a nine-minute ceasefire "
    "and my pillow signed as witness."
)
CAP = 120


def main() -> None:
    if "\n" in EXCUSE:
        raise SystemExit("the excuse must be a single line")
    if len(EXCUSE) > CAP:
        raise SystemExit(f"excuse is {len(EXCUSE)} chars, cap is {CAP}")
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
    except OSError:
        target = "entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
