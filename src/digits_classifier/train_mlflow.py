import os

import mlflow
import torch
from torch import nn

from digits_classifier.train_manual import accuracy, load_data, make_model

TRACKING_URI = os.getenv("MLFLOW_TRACKING_URI", "http://127.0.0.1:5000")
RUNS = [(0.01, 30, 32), (0.1, 30, 64), (0.001, 100, 32)]


def train(lr, epochs, hidden, log_outputs=None):
    torch.manual_seed(0)
    X_train, X_test, y_train, y_test = load_data()
    model = make_model(hidden)
    optimizer = torch.optim.Adam(model.parameters(), lr=lr)
    loss_fn = nn.CrossEntropyLoss()

    with mlflow.start_run(run_name=f"lr={lr}, hidden={hidden}"):
        mlflow.log_params({"lr": lr, "epochs": epochs, "hidden": hidden})
        losses = []
        for epoch in range(epochs):
            optimizer.zero_grad()
            loss = loss_fn(model(X_train), y_train)
            loss.backward()
            optimizer.step()
            losses.append(loss.item())
            mlflow.log_metric("train_loss", losses[-1], step=epoch)

        model.eval()
        acc = accuracy(model, X_test, y_test)
        mlflow.log_metric("test_accuracy", acc)
        if log_outputs is not None:
            log_outputs(model, losses, X_test, y_test)
        print(f"lr={lr}, hidden={hidden}: test accuracy = {acc:.3f}")


def run_experiment(log_outputs=None):
    mlflow.set_tracking_uri(TRACKING_URI)
    mlflow.set_experiment("digits")
    for lr, epochs, hidden in RUNS:
        train(lr, epochs, hidden, log_outputs=log_outputs)


if __name__ == "__main__":
    run_experiment()
