# Experiment 28: Demonstrate the Bias-Variance tradeoff by testing a classifier with varying complexity
from sklearn.tree import DecisionTreeClassifier
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
X, y = make_moons(n_samples=300, noise=0.25, random_state=7)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=7
)
for depth in [1, 2, 3, 5, None]:
    model = DecisionTreeClassifier(max_depth=depth, random_state=7)
    model.fit(X_train, y_train)
    print("Depth:", depth,
          "Train:", round(model.score(X_train, y_train), 3),
          "Test:", round(model.score(X_test, y_test), 3))
Depth: 1 Train: ... Test: ...
Depth: 2 Train: ... Test: ...
Depth: 3 Train: ... Test: ...
Depth: 5 Train: ... Test: ...
Depth: None Train: ... Test: ...
(Exact scores depend on the dataset split and library version.)
