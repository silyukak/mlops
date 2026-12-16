import time

import torch
import torch.nn as nn
from torch.profiler import ProfilerActivity, profile, record_function, schedule

model = nn.Sequential(nn.Linear(512, 2048), nn.ReLU(), nn.Linear(2048, 10))
optimizer = torch.optim.SGD(model.parameters(), lr=0.01)
loss_fn = nn.CrossEntropyLoss()


def load_batch():
    time.sleep(0.02)
    return torch.rand(256, 512), torch.randint(0, 10, (256,))


def save_trace(prof):
    prof.export_chrome_trace("loop.trace.json")
    print("saved loop.trace.json")


with profile(
    activities=[ProfilerActivity.CPU],
    schedule=schedule(wait=1, warmup=1, active=3),
    on_trace_ready=save_trace,
) as prof:
    for step in range(5):
        with record_function("load_batch"):
            x, y = load_batch()
        with record_function("forward"):
            loss = loss_fn(model(x), y)
        with record_function("backward"):
            optimizer.zero_grad()
            loss.backward()
        with record_function("optimizer_step"):
            optimizer.step()
        prof.step()

print(prof.key_averages().table(sort_by="cpu_time_total", row_limit=8))
