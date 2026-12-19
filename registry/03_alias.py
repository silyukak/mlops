import sys

from mlflow import MlflowClient

client = MlflowClient()

alias, version = sys.argv[1:3]

client.set_registered_model_alias("iris-model", alias, version)

model = client.get_registered_model("iris-model")

print("aliases:", model.aliases)
