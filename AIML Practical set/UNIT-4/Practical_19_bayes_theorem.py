# Experiment 19: Calculate conditional and posterior probabilities using Bayes' Theorem
prior = 0.01
sensitivity = 0.90
false_positive_rate = 0.05
p_positive = (sensitivity * prior +
              false_positive_rate * (1 - prior))
posterior = sensitivity * prior / p_positive
print("P(positive):", round(p_positive, 4))
print("P(condition | positive):", round(posterior, 4))
P(positive): 0.0585
P(condition | positive): 0.1538
