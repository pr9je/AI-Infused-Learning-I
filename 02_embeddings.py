import math

compressor = [0.9, 0.8, 0.1]
motor = [0.8, 0.7, 0.2]
banana = [0.1, 0.2, 0.9]

def cosine_similarity(a, b):
    dot_product = sum( x * y for x, y in zip(a,b))

    magnitude_a = math.sqrt(sum(x**2 for x in a))
    magnitude_b = math.sqrt(sum(y**2 for y in b))

    return dot_product / (magnitude_a * magnitude_b)

print("Compressor vs Motor:", round(cosine_similarity(compressor, motor),4))

print("Compressor vs Banana:", round(cosine_similarity(compressor, banana),4))