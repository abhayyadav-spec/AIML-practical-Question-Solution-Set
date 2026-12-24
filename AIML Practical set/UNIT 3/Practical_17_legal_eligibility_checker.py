# Experiment 17: Create a Legal Eligibility Checker using rule-based reasoning
def check_eligibility(age):
    result = {
        "Voting (illustrative age rule)": age >= 18,
        "Driving (illustrative learner threshold)": age >= 18,
        "Adult employment (general example)": age >= 18
    }
    return result
age = int(input("Enter age: "))
for rule, eligible in check_eligibility(age).items():
    print(rule + ":", "Eligible" if eligible else "Not eligible")
Enter age: 20
Voting (illustrative age rule): Eligible
Driving (illustrative learner threshold): Eligible
Adult employment (general example): Eligible
