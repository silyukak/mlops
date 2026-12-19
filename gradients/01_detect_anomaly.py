import sys

import torch

if "--anomaly" in sys.argv:
    torch.autograd.set_detect_anomaly(True)

eps = 1e-8 if "--fix" in sys.argv else 0.0

x = torch.tensor([4.0, 1.0, 0.0], requires_grad=True)
mask = torch.tensor([1.0, 1.0, 0.0])

y = torch.sqrt(x + eps)
loss = (y * mask).sum()

print("loss =", loss.item())

loss.backward()

print("x.grad =", x.grad)
