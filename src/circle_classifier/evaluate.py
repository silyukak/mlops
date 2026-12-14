import json
from pathlib import Path

import pandas as pd
import torch
from model import CircleClassifier


def main() -> None:
    df = pd.read_csv("data/prepared/test.csv")

    x = torch.tensor(
        df[["x1", "x2"]].to_numpy(),
        dtype=torch.float32,
    )
    y = torch.tensor(
        df["label"].to_numpy(),
        dtype=torch.int64,
    )

    checkpoint = torch.load(
        "models/model.pt",
        map_location="cpu",
        weights_only=True,
    )

    model = CircleClassifier(hidden=checkpoint["hidden"])
    model.load_state_dict(checkpoint["model_state_dict"])
    model.eval()

    with torch.inference_mode():
        logits = model(x)
        predictions = (logits >= 0).long()

    accuracy = (predictions == y).float().mean().item()

    metrics = {
        "accuracy": accuracy,
    }

    with Path("metrics.json").open("w", encoding="utf-8") as file:
        json.dump(metrics, file, indent=2)
        file.write("\n")

    print(f"Test accuracy: {accuracy:.4f}")


if __name__ == "__main__":
    main()
