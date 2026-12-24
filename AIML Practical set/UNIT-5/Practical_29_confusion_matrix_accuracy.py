# Experiment 29: Calculate classifier accuracy using a confusion matrix
TP = 40
TN = 50
FP = 5
FN = 5
total = TP + TN + FP + FN
accuracy = (TP + TN) / total * 100
print("TP:", TP, "TN:", TN, "FP:", FP, "FN:", FN)
print("Accuracy:", round(accuracy, 2), "%")
TP: 40 TN: 50 FP: 5 FN: 5
Accuracy: 90.0 %
