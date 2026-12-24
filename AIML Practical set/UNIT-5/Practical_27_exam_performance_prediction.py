# Experiment 27: Predict examination outcomes using attendance and internal assessment data
def predict_result(attendance, internal_marks):
    if attendance >= 75 and internal_marks >= 40:
        return "Likely to Pass"
    return "Needs Improvement"
attendance = 82
internal_marks = 65
print("Predicted outcome:",
      predict_result(attendance, internal_marks))
Predicted outcome: Likely to Pass
