from pathlib import Path
from tempfile import TemporaryDirectory

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import mlflow
import mlflow.pytorch
import torch

from digits_classifier.train_mlflow import run_experiment


def plot_loss(losses):
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(losses)
    ax.set_xlabel("epoch")
    ax.set_ylabel("train loss")
    ax.set_title("Обучение модели")
    return fig


def plot_predictions(model, X, y):
    with torch.no_grad():
        predictions = model(X[:12]).argmax(1)
    fig, axes = plt.subplots(2, 6, figsize=(10, 4))
    for i, ax in enumerate(axes.flat):
        actual = y[i].item()
        predicted = predictions[i].item()
        ax.imshow(X[i].reshape(8, 8), cmap="gray_r")
        ax.set_title(
            f"{actual} → {predicted}",
            color="green" if actual == predicted else "red",
        )
        ax.axis("off")
    fig.tight_layout()
    return fig


def log_outputs(model, losses, X_test, y_test):
    fig = plot_loss(losses)
    with TemporaryDirectory() as directory:
        loss_path = Path(directory) / "loss.png"
        fig.savefig(loss_path)
        mlflow.log_artifact(str(loss_path))
    plt.close(fig)

    fig = plot_predictions(model, X_test, y_test)
    mlflow.log_figure(fig, "predictions.png")
    plt.close(fig)

    mlflow.pytorch.log_model(
        model,
        name="model",
        input_example=X_test[:5].numpy(),
        serialization_format="pickle",
    )


if __name__ == "__main__":
    run_experiment(log_outputs=log_outputs)
