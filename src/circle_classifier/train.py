import hashlib
import os
import subprocess
from pathlib import Path

import mlflow
import pandas as pd
import torch
import yaml
from model import CircleClassifier
from torch import nn

TRACKING_URI = os.getenv("MLFLOW_TRACKING_URI", "http://127.0.0.1:5000")
EXPERIMENT_NAME = "circle-classifier"


def main() -> None:
    with Path("params.yaml").open(encoding="utf-8") as file:
        params = yaml.safe_load(file)["train"]

    torch.manual_seed(params["seed"])

    train_path = Path("data/prepared/train.csv")
    df = pd.read_csv(train_path)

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

    git_commit = subprocess.check_output(
        ["git", "rev-parse", "HEAD"],
        text=True,
    ).strip()

    train_data_md5 = hashlib.md5(train_path.read_bytes()).hexdigest()
    dvc_exp = os.getenv("DVC_EXP_NAME", "workspace")

    mlflow.set_tracking_uri(TRACKING_URI)
    mlflow.set_experiment(EXPERIMENT_NAME)

    with mlflow.start_run() as run:
        mlflow.log_params(params)

        mlflow.set_tags(
            {
                "git_commit": git_commit,
                "train_data_md5": train_data_md5,
                "dvc_exp": dvc_exp,
            }
        )

        model.train()

        for epoch in range(params["epochs"]):
            optimizer.zero_grad()

            logits = model(x)
            loss = criterion(logits, y)

            loss.backward()
            optimizer.step()

            mlflow.log_metric("train_loss", loss.item(), step=epoch + 1)

            if (epoch + 1) % 20 == 0:
                print(f"Epoch {epoch + 1}: loss = {loss.item():.6f}")

        output_dir = Path("models")
        output_dir.mkdir(parents=True, exist_ok=True)

        model_path = output_dir / "model.pt"

        torch.save(
            {
                "model_state_dict": model.state_dict(),
                "hidden": params["hidden"],
            },
            model_path,
        )

        mlflow.log_artifact(str(model_path))

        run_id = run.info.run_id
        (output_dir / "run_id.txt").write_text(
            f"{run_id}\n",
            encoding="utf-8",
        )

        print(f"Model saved to {model_path}")
        print(f"MLflow run ID: {run_id}")


if __name__ == "__main__":
    main()
