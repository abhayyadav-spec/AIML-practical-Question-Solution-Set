# Experiment 30: Implement a rule-based/distance-based classifier for loan approval and evaluate it
from sklearn.metrics import precision_score, recall_score, f1_score
def loan_decision(income, credit_score):
    return 1 if income >= 30000 and credit_score >= 650 else 0
# Sample actual labels and model predictions
actual = [1, 1, 0, 0, 1, 0]
predicted = [
    loan_decision(40000, 700),
    loan_decision(35000, 680),
    loan_decision(20000, 600),
    loan_decision(25000, 620),
    loan_decision(32000, 660),
    loan_decision(45000, 610)
]
print("Predictions:", predicted)
print("Precision:", round(precision_score(actual, predicted), 2))
print("Recall:", round(recall_score(actual, predicted), 2))
print("F1-score:", round(f1_score(actual, predicted), 2))
Predictions: [1, 1, 0, 0, 1, 0]
Precision: 1.0
Recall: 1.0
F1-score: 1.0
