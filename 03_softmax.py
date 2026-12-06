import math

def softmax(logits):
    max_logit = max(logits)

    exp_values = [math.exp(z - max_logit) for z in logits]

    total = sum(exp_values)

    return [ value / total for value in exp_values]

tokens = ["overheating", "running", "damaged"]

logits = [2.0, 1.0, 0.0]

probabilities = softmax(logits)

for token, probability in zip(tokens, probabilities):
    print(f"Token: {token}, Probability: {probability:.4f}")

print("Sum:", sum(probabilities))
