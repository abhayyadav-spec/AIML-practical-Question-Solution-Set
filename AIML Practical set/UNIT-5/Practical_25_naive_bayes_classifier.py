# Experiment 25: Develop a simple Naive Bayes classifier for a small dataset
from sklearn.naive_bayes import GaussianNB
# Features: [hours_studied, attendance_percent]
X = [[1, 55], [2, 60], [3, 65], [6, 85],
     [7, 90], [8, 95], [2, 50], [7, 80]]
y = ["Fail", "Fail", "Fail", "Pass",
     "Pass", "Pass", "Fail", "Pass"]
model = GaussianNB()
model.fit(X, y)
prediction = model.predict([[6, 82]])
print("Predicted result:", prediction[0])
Predicted result: Pass
