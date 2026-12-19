import os

os.environ["KERAS_BACKEND"] = "tensorflow"
# Уровень логирования TensorFlow: FATAL=3, ERROR=2, WARNING=1, INFO=0
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"

import keras

model = keras.applications.MobileNetV2(weights="imagenet")

print(f"weights in model: {model.count_params():,}")
print("input shape:", model.input_shape)

model.export("models/tf_saved_model", verbose=False)

print("saved models/tf_saved_model/")
