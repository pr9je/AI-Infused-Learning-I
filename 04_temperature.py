import math


def softmax(logits, temperature=1.0):
    if temperature <= 0:
        raise ValueError("Temperature must be positive")

    maximum = max(logits)

    exp_values = [math.exp((z - maximum) / temperature) for z in logits]

    total = sum(exp_values)

    return [value / total for value in exp_values]


logits = [2.0, 1.0, 0.0]

for temperature in [0.1, 0.5, 1.0, 2.0]:
    probabilities = softmax(logits, temperature)

    print(f"Temperature: {temperature} |",[round(p, 4) for p in probabilities])