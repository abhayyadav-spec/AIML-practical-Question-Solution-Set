# Experiment 20: Implement a Bayesian Network and compute joint probabilities
# Illustrative probabilities for a simplified network
P_B = 0.001
P_E = 0.002
P_A_given_BE = 0.95
P_A_given_notB_E = 0.94
P_A_given_B_notE = 0.29
P_A_given_notB_notE = 0.001
# Joint probability P(B, E, A)
joint = P_B * P_E * P_A_given_BE
print("P(Burglary, Earthquake, Alarm):", joint)
# Joint probability P(not B, not E, not A)
joint_no = ((1-P_B) * (1-P_E) * (1-P_A_given_notB_notE))
print("P(no burglary, no earthquake, no alarm):", joint_no)
P(Burglary, Earthquake, Alarm): 1.9e-06
P(no burglary, no earthquake, no alarm): 0.995006002
