import mlflow

from digits_classifier.train_mlflow import TRACKING_URI

mlflow.set_tracking_uri(TRACKING_URI)
finished = "attributes.status = 'FINISHED'"

runs = mlflow.search_runs(
    experiment_names=["digits"],
    filter_string=f"{finished} AND metrics.test_accuracy >= 0",
    order_by=["metrics.test_accuracy DESC"],
)
if runs.empty:
    raise SystemExit("Сначала запустите train_mlflow.py для этого сервера.")

columns = ["tags.mlflow.runName", "params.lr", "params.hidden", "metrics.test_accuracy"]
print(runs[columns])

good = mlflow.search_runs(
    experiment_names=["digits"],
    filter_string=f"{finished} AND params.hidden = '32' AND metrics.test_accuracy > 0.9",
)
if good.empty:
    print("Для hidden=32 нет запусков с test_accuracy > 0.9.")
else:
    print(good[["tags.mlflow.runName", "metrics.test_accuracy"]])

best = runs.iloc[0]
print("Лучший run:", best["tags.mlflow.runName"], best["run_id"])
