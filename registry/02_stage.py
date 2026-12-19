import sys

from mlflow import MlflowClient

client = MlflowClient()

version, stage = sys.argv[1:3]

client.transition_model_version_stage("iris-model", version, stage)

for model_version in client.search_model_versions("name='iris-model'"):
    print(f"version {model_version.version}: stage = {model_version.current_stage}")
