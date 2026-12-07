import random
import math


def softmax(logits, temperature=1.0):
    exp_values = [math.exp((z - max(logits)) / temperature) for z in logits]
    return [e / sum(exp_values) for e in exp_values]


tokens = ["overheating", "running", "damaged"]
logits = [2.0, 1.0, 0.0]

probabilities = softmax(logits, temperature=1.0)

for i in range(10):
    selected_token = random.choices(tokens,weights=probabilities,k=1/)[0]

    print(f"Sample {i + 1}: {selected_token}")

    