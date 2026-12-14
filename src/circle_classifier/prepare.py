from pathlib import Path

import pandas as pd
import yaml


def main() -> None:
    with Path("params.yaml").open(encoding="utf-8") as file:
        params = yaml.safe_load(file)["prepare"]

    test_size = params["test_size"]
    seed = params["seed"]

    df = pd.read_csv("data/raw.csv")

    df = df.sample(frac=1, random_state=seed).reset_index(drop=True)

    split_index = int(len(df) * (1 - test_size))

    train = df.iloc[:split_index]
    test = df.iloc[split_index:]

    output_dir = Path("data/prepared")
    output_dir.mkdir(parents=True, exist_ok=True)

    train.to_csv(output_dir / "train.csv", index=False)
    test.to_csv(output_dir / "test.csv", index=False)

    print(f"Total samples: {len(df)}")
    print(f"Train samples: {len(train)}")
    print(f"Test samples: {len(test)}")


if __name__ == "__main__":
    main()
