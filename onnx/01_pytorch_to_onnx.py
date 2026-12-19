import torch
from torchvision.models import MobileNet_V2_Weights, mobilenet_v2

model = mobilenet_v2(weights=MobileNet_V2_Weights.IMAGENET1K_V1)
model.eval()

n_weights = sum(p.numel() for p in model.parameters())
print(f"weights in model: {n_weights:,}")

example_input = torch.rand(1, 3, 224, 224)  # N, RGB, H, W
print("example input shape:", list(example_input.shape))

torch.onnx.export(
    model,
    (example_input,),
    "models/mobilenet_pt.onnx",
    input_names=["image"],
    output_names=["scores"],
    external_data=False,
)

print("saved models/mobilenet_pt.onnx")
