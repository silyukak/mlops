import lightning as L
import mlflow
import mlflow.pytorch
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset

from digits_classifier.train_manual import load_data, make_model
from digits_classifier.train_mlflow import TRACKING_URI


class DigitsModel(L.LightningModule):
    def __init__(self, hidden, lr):
        super().__init__()
        self.lr = lr
        self.net = make_model(hidden)
        self.loss_fn = nn.CrossEntropyLoss()

    def forward(self, x):
        return self.net(x)

    def training_step(self, batch, batch_idx):
        x, y = batch
        loss = self.loss_fn(self(x), y)
        self.log("train_loss", loss, on_step=False, on_epoch=True)
        return loss

    def validation_step(self, batch, batch_idx):
        x, y = batch
        logits = self(x)
        self.log("val_loss", self.loss_fn(logits, y))
        self.log("val_accuracy", (logits.argmax(1) == y).float().mean())

    def configure_optimizers(self):
        return torch.optim.Adam(self.parameters(), lr=self.lr)


def train(lr, epochs, hidden):
    L.seed_everything(0)
    X_train, X_val, y_train, y_val = load_data()
    train_loader = DataLoader(TensorDataset(X_train, y_train), batch_size=64, shuffle=True)
    val_loader = DataLoader(TensorDataset(X_val, y_val), batch_size=64)
    model = DigitsModel(hidden=hidden, lr=lr)
    trainer = L.Trainer(max_epochs=epochs, accelerator="cpu", devices=1, enable_progress_bar=False)
    with mlflow.start_run(run_name=f"lr={lr}, hidden={hidden}"):
        trainer.fit(model, train_loader, val_loader)


if __name__ == "__main__":
    mlflow.set_tracking_uri(TRACKING_URI)
    mlflow.set_experiment("digits-autolog")
    mlflow.pytorch.autolog()
    train(lr=0.01, epochs=10, hidden=32)
    train(lr=0.1, epochs=10, hidden=64)
    train(lr=0.001, epochs=20, hidden=32)
