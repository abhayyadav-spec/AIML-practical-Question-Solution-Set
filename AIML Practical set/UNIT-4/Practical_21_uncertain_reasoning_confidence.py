# Experiment 21: Handle uncertain reasoning using confidence values and probability weights
rules = [
    ("Battery issue", 0.8, 0.9),
    ("Battery issue", 0.6, 0.7),
    ("Fuel issue", 0.4, 0.8)
]
weighted = {}
weights = {}
for conclusion, confidence, weight in rules:
    weighted[conclusion] = weighted.get(conclusion, 0) + confidence * weight
    weights[conclusion] = weights.get(conclusion, 0) + weight
for conclusion in weighted:
    score = weighted[conclusion] / weights[conclusion]
    print(conclusion, "confidence score:", round(score, 2))
Battery issue confidence score: 0.71
Fuel issue confidence score: 0.4
