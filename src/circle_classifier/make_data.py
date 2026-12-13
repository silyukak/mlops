"""Generate the raw circle classification dataset for DVC."""

import csv
from pathlib import Path
from random import Random


def main() -> None:
    rng = Random(42)
    path = Path("data/raw.csv")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["x1", "x2", "label"])
        for _ in range(2000):
            x1, x2 = rng.uniform(-1, 1), rng.uniform(-1, 1)
            writer.writerow([x1, x2, int(x1**2 + x2**2 < 0.5)])


if __name__ == "__main__":
    main()
