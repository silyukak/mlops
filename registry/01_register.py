import sys

import mlflow
import mlflow.sklearn
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

mlflow.set_experiment("iris")

c_value = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0)

with mlflow.start_run() as run:
    model = LogisticRegression(C=c_value, max_iter=500).fit(X_train, y_train)

    accuracy = model.score(X_test, y_test)

    mlflow.log_param("C", c_value)
    mlflow.log_metric("accuracy", accuracy)

    info = mlflow.sklearn.log_model(
        model,
        name="model",
        registered_model_name="iris-model",
        input_example=X_test[:1],
    )

print(f"C={c_value} accuracy={accuracy:.3f}")
print("registered iris-model version:", info.registered_model_version)
print("run id:", run.info.run_id)
