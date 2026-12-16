import torch
import torch.nn as nn
from torch.profiler import ProfilerActivity, profile

model = nn.Sequential(nn.Linear(512, 2048), nn.ReLU(), nn.Linear(2048, 10))
x = torch.rand(256, 512)

with profile(activities=[ProfilerActivity.CPU]) as prof:
    out = model(x)
    out.sum().backward()

print(prof.key_averages().table(sort_by="cpu_time_total", row_limit=10))
