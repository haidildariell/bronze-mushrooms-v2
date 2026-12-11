"""Write the one-line entry for the 3-ingredient recipe bounty."""

import os

ENTRY = (
    "Mushrooms, butter, thyme: tear, dry-sear untouched 4 minutes till "
    "squeaking and bronze, then foaming butter-thyme 40 seconds"
    "\u2014steakhouse depth, no steak."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
