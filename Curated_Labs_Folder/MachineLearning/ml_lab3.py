# Neural Networks Lab 3

from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier

DATA = Path(__file__).parent

digits = load_digits() # built into scikit-learn, no file needed

churn = pd.read_csv(DATA / "data/churn.csv")

#----
# e1:
print(digits.data.shape)
print(digits.target[:10])

plt.imshow(digits.images[0], cmap="Greys")
plt.show()

# print(digits.images[0].shape) # Output: (8, 8) # 8x8 pixel image

# print(digits.data[0].shape) # Output: (64,) # 64 pixel values in a 1D array. This flattened form is convenient for machine-learning models.

""" No pixel information is removed. The pixels are only rearranged into a single row.
This produces 64 input values and, the network learns from 1,797 labelled examples. """

#----
# e2:

# Exercise 2

X = digits.data
y = digits.target

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# print(X_train.shape) # Outputs 80% of the data for training
# print(X_test.shape)
# """ Outputs 20% of the data for testing (target labels are not used for training, only for evaluation) """

# Train the model using the training data and evaluate it on the test data. Use a logistic regression model as a baseline.


baseline = LogisticRegression(max_iter=5000)
baseline.fit(X_train, y_train)
baseline_accuracy = baseline.score(X_test, y_test)

print("Baseline accuracy:", round(baseline_accuracy, 3))

#----
# e3:

# Exercise 3

X_train_scaled = X_train / 16
X_test_scaled = X_test / 16

mlp = MLPClassifier(
    hidden_layer_sizes=(50,),
    max_iter=1000,
    random_state=42
)

mlp.fit(X_train_scaled, y_train)

mlp_accuracy = mlp.score(X_test_scaled, y_test)

print("Neural-network accuracy:", round(mlp_accuracy, 3))

# Compare the accuracy of the neural network to the baseline logistic regression model. Which one performs better? Why do you think that is?
print("Logistic regression (baseline):", round(baseline_accuracy, 3))
print("Neural network:", round(mlp_accuracy, 3))

#----
# e4: