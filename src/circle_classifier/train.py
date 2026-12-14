from pathlib import Path

import pandas as pd
import torch
import yaml
from model import CircleClassifier
from torch import nn


def main() -> None:
    with Path("params.yaml").open(encoding="utf-8") as file:
        params = yaml.safe_load(file)["train"]

    torch.manual_seed(params["seed"])

    df = pd.read_csv("data/prepared/train.csv")

    x = torch.tensor(
        df[["x1", "x2"]].to_numpy(),
        dtype=torch.float32,
    )
    y = torch.tensor(
        df["label"].to_numpy(),
        dtype=torch.float32,
    )

    model = CircleClassifier(hidden=params["hidden"])

    criterion = nn.BCEWithLogitsLoss()
    optimizer = torch.optim.Adam(
        model.parameters(),
        lr=params["lr"],
    )

    model.train()

    for epoch in range(params["epochs"]):
        optimizer.zero_grad()

        logits = model(x)
        loss = criterion(logits, y)

        loss.backward()
        optimizer.step()

        if (epoch + 1) % 20 == 0:
            print(f"Epoch {epoch + 1}: loss = {loss.item():.6f}")

    output_dir = Path("models")
    output_dir.mkdir(parents=True, exist_ok=True)

    torch.save(
        {
            "model_state_dict": model.state_dict(),
            "hidden": params["hidden"],
        },
        output_dir / "model.pt",
    )

    print("Model saved to models/model.pt")


if __name__ == "__main__":
    main()
