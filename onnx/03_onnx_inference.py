import numpy as np
import onnxruntime as ort
from PIL import Image
from torchvision.models import MobileNet_V2_Weights

# Названия 1000 классов ImageNet
labels = MobileNet_V2_Weights.IMAGENET1K_V1.meta["categories"]


def run(path, image):
    session = ort.InferenceSession(path, providers=["CPUExecutionProvider"])
    input_tensor = session.get_inputs()[0]

    print(f"\n{path}: {input_tensor.name} {input_tensor.shape}")

    return session.run(None, {input_tensor.name: image})[0][0]


def show_top3(probabilities):
    for index in np.argsort(probabilities)[::-1][:3]:
        print(f"{labels[index]:20s} {probabilities[index]:.1%}")


# Загрузка изображения
with Image.open("data/cat.jpg") as picture:
    image = picture.convert("RGB").resize((224, 224))
    pixels = np.asarray(image, dtype=np.float32) / 255.0

# Предобработка и инференс PyTorch-модели
mean = np.array([0.485, 0.456, 0.406], dtype=np.float32)
std = np.array([0.229, 0.224, 0.225], dtype=np.float32)

x_pt = ((pixels - mean) / std).transpose(2, 0, 1)[None]
scores = run("models/mobilenet_pt.onnx", x_pt)

exp_scores = np.exp(scores - scores.max())
show_top3(exp_scores / exp_scores.sum())

# Предобработка и инференс TensorFlow-модели
x_tf = (pixels * 2 - 1)[None]
show_top3(run("models/mobilenet_tf.onnx", x_tf))
