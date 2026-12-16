from pathlib import Path

import torch
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from torch import nn


def load_data():
    digits = load_digits()
    X = torch.tensor(digits.data / 16.0, dtype=torch.float32)
    y = torch.tensor(digits.target, dtype=torch.long)
    return train_test_split(X, y, test_size=0.2, random_state=42)


def make_model(hidden):
    return nn.Sequential(nn.Linear(64, hidden), nn.ReLU(), nn.Linear(hidden, 10))


def accuracy(model, X, y):
    with torch.no_grad():
        return (model(X).argmax(1) == y).float().mean().item()


def train(lr: float, epochs: int, hidden: int) -> float:
    torch.manual_seed(0)
    X_train, X_test, y_train, y_test = load_data()
    model = make_model(hidden)
    optimizer = torch.optim.Adam(model.parameters(), lr=lr)
    loss_fn = nn.CrossEntropyLoss()

    for epoch in range(epochs):
        optimizer.zero_grad()
        loss = loss_fn(model(X_train), y_train)
        loss.backward()
        optimizer.step()
        print(f"epoch {epoch}: loss={loss.item():.4f}")

    acc = accuracy(model, X_test, y_test)
    print("test accuracy:", acc)
    model_dir = Path("models/digits")
    model_dir.mkdir(parents=True, exist_ok=True)
    torch.save(model, model_dir / f"model_lr{lr}_h{hidden}.pt")
    return acc


if __name__ == "__main__":
    train(lr=0.01, epochs=30, hidden=32)
    train(lr=0.1, epochs=30, hidden=64)
    train(lr=0.001, epochs=45, hidden=32)
