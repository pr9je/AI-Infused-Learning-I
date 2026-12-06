vocabulary = {
    "The": 0,
    "compressor": 1,
    "is": 2,
    "overheating": 3,
    "pressure": 4,
    ".": 5
}

text = "The compressor is overheating ."

tokens = text.split()
token_ids = [vocabulary[token] for token in tokens]

print("Original text:", text)
print("Tokens:", tokens)
print("Token IDs:", token_ids)