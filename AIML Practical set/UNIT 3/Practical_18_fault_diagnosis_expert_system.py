# Experiment 18: Build a rule-based Expert System for Fault Diagnosis using IF-THEN production rules
def diagnose(symptoms):
    if "engine_not_cranking" in symptoms and "lights_dim" in symptoms:
        return "Possible weak or discharged battery"
    if "engine_cranks" in symptoms and "engine_does_not_start" in symptoms:
        return "Possible fuel or ignition system issue"
    if "brake_warning" in symptoms:
        return "Have the braking system inspected promptly"
    return "Insufficient symptoms; seek a qualified mechanic"
observed = {"engine_not_cranking", "lights_dim"}
print("Diagnosis:", diagnose(observed))
Diagnosis: Possible weak or discharged battery
