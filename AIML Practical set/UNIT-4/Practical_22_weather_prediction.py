# Experiment 22: Predict weather conditions using probabilistic/Bayesian reasoning
def predict_weather(humidity, temperature):
    scores = {
        "Rainy": (0.7 if humidity >= 70 else 0.2) *
                 (0.7 if temperature < 30 else 0.3),
        "Sunny": (0.2 if humidity >= 70 else 0.8) *
                 (0.8 if temperature >= 25 else 0.4),
        "Cloudy": 0.45 * 0.5
    }
    return max(scores, key=scores.get), scores
humidity = 80
temperature = 27
label, probabilities = predict_weather(humidity, temperature)
print("Prediction:", label)
print("Scores:", probabilities)
Prediction: Rainy
Scores: {'Rainy': 0.49, 'Sunny': 0.04, 'Cloudy': 0.225}
