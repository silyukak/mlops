import sys

import mlflow.pyfunc
import numpy as np

uri = sys.argv[1]

model = mlflow.pyfunc.load_model(uri)

print("loaded:", uri)
print("run id:", model.metadata.run_id)

flower = np.array([[6.1, 2.8, 4.7, 1.2]])

names = ["setosa", "versicolor", "virginica"]

print("prediction:", names[model.predict(flower)[0]])
