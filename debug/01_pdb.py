import torch
import torch.nn as nn

torch.manual_seed(0)
x = torch.rand(100, 2)
y = (x.sum(dim=1) > 1).float().unsqueeze(1)  # Binary labels based on sum of features

model = nn.Sequential(nn.Linear(2, 8), nn.ReLU(), nn.Linear(8, 1))
optimizer = torch.optim.SGD(model.parameters(), lr=0.1)
loss_fn = nn.BCEWithLogitsLoss()

for step in range(5):
    breakpoint()
    out = model(x)
    loss = loss_fn(out, y)
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    print(f"step={step} loss={loss.item():.4f}")
