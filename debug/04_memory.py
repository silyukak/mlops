import torch
import torch.nn as nn
from torch.profiler import ProfilerActivity, profile

model = nn.Sequential(nn.Linear(1024, 4096), nn.ReLU(), nn.Linear(4096, 10))

for batch_size in [64, 1024]:
    x = torch.rand(batch_size, 1024)
    model.zero_grad(set_to_none=True)
    with profile(activities=[ProfilerActivity.CPU], profile_memory=True) as prof:
        model(x).sum().backward()
    print(f"batch_size={batch_size}")
    print(prof.key_averages().table(sort_by="self_cpu_memory_usage", row_limit=5))
