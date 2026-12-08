# Neural Networks Lab 3

from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import confusion_matrix
from sklearn.metrics import accuracy_score, recall_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.compose import TransformedTargetRegressor
from sklearn.linear_model import LinearRegression
from sklearn.neural_network import MLPRegressor

DATA = Path(__file__).parent

digits = load_digits() # built into scikit-learn, no file needed

churn = pd.read_csv(DATA / "data/churn.csv")

# Adding apartmens dataset for exercise 10 (challenge)
apartments = pd.read_csv(DATA / "data/apartments.csv")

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

""" On this test set, the neural network correctly classifies a greater proportion of the handwritten-digit images than the logistic-regression baseline. """

#----
# e4:

y_pred = mlp.predict(X_test_scaled)

# Create a confusion matrix to visualize the performance of the model. The confusion matrix shows how many examples of each digit were correctly classified and how many were misclassified as other digits.
matrix = confusion_matrix(y_test, y_pred)

print(matrix)

# Print only the missclassified examples: Comparing the predicted labels to the true labels and printing only the examples where they differ.
for real_digit in range(10):
    for predicted_digit in range(10):
        count = matrix[real_digit, predicted_digit]

        if real_digit != predicted_digit and count > 0:
            print(
                f"Real {real_digit}, predicted {predicted_digit}: {count}"
            )

# Most values are on the diagonal, so most images were classified correctly. Values outside the diagonal show the mistakes.

#----
# e5:

network_sizes = [
    (5,),
    (20,),
    (100,),
    (100, 50)
]

for size in network_sizes:
    test_mlp = MLPClassifier(
        hidden_layer_sizes=size,
        max_iter=1000,
        random_state=42
    )

    test_mlp.fit(X_train_scaled, y_train)
    test_accuracy = test_mlp.score(X_test_scaled, y_test)

    print(size, round(test_accuracy, 3))

""" The network with only 5 hidden neurons performs worse. But, increasing the size from 20 to 100 neurons, or adding another hidden layer, does not improve the test accuracy here. Therefore, a bigger neural network is not always better. """

#----
# e6:

plt.plot(mlp.loss_curve_)
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.title("Neural network loss during training")
plt.show()

print("Number of epochs:", mlp.n_iter_)


""" The loss decreases quickly during the first epochs.
It then decreases more slowly and eventually flattens out. This means that the network learns rapidly at first, but later epochs produce progressively smaller improvements.
mlp.n_iter_ shows how many epochs the network completed. """

#----
# e7:

wrong_indices = (y_pred != y_test).nonzero()[0]
first_wrong = wrong_indices[0]

plt.imshow(
    X_test[first_wrong].reshape(8, 8),
    cmap="Greys"
)
plt.title(
    f"Real: {y_test[first_wrong]}, "
    f"Prediction: {y_pred[first_wrong]}"
)
plt.show()

print("Real digit:", y_test[first_wrong])
print("Network's guess:", y_pred[first_wrong])

""" The real digit is 6, but the network predicted 8.
The handwritten shape contains closed or nearly closed areas, which may make it resemble an 8 in this low-resolution image.
Yes, I myself would correctly have guessed 6 and not 8. Actually not even a guess. That is clearly not an eight as the left side arc also reveals in combination with the vertically flipped hook atop. """
#----
# e8:

# Exercise 8

X_churn = churn.drop(columns=["customer_id", "churned"])
y_churn = churn["churned"]

Xc_train, Xc_test, yc_train, yc_test = train_test_split(
    X_churn,
    y_churn,
    test_size=0.2,
    random_state=42,
    stratify=y_churn
)

# Without scaling
mlp_unscaled = MLPClassifier(
    hidden_layer_sizes=(20,),
    max_iter=1000,
    random_state=42
)

mlp_unscaled.fit(Xc_train, yc_train)
pred_unscaled = mlp_unscaled.predict(Xc_test)

# With scaling
mlp_scaled = make_pipeline(
    StandardScaler(),
    MLPClassifier(
        hidden_layer_sizes=(20,),
        max_iter=1000,
        random_state=42
    )
)

mlp_scaled.fit(Xc_train, yc_train)
pred_scaled = mlp_scaled.predict(Xc_test)

# Compare the results
accuracy_unscaled = accuracy_score(yc_test, pred_unscaled)
recall_unscaled = recall_score(yc_test, pred_unscaled)

accuracy_scaled = accuracy_score(yc_test, pred_scaled)
recall_scaled = recall_score(yc_test, pred_scaled)

print(
    "Without scaling:",
    "accuracy =", round(accuracy_unscaled, 2),
    "recall =", round(recall_unscaled, 2)
)

print(
    "With scaling:",
    "accuracy =", round(accuracy_scaled, 2),
    "recall =", round(recall_scaled, 2)
)


""" Both models have approximately the same overall accuracy. However, scaling increases recall for churned customers from about 0.12 to about 0.24.
The scaled model is therefore better at finding customers who actually churn, even though accuracy alone does not show that. This demonstrates why accuracy should not be the only metric used with an imbalanced target. """

#----
# e9 - Written answer:
""" I recommend using logistic regression rather than the neural network.
The model should be only as complicated as the problem requires. A more complex model is not automatically a better one.

Reason 1:
The churn dataset contains only 1,000 customers and a small number of tabular features. A neural network is unnecessarily complex for such a small dataset.

Reason 2:
Logistic regression is easier to interpret. Its coefficients can help explain which customer characteristics are associated with churn, while the neural network is more difficult to explain.
Before choosing the final model, I would also compare recall for churned customers, because accuracy alone can hide poor performance on the smaller churned class. """

#----
# e10 (challenge):

# apartments.shape

Xa = apartments.drop(columns="price_kr") # Can be thought of as Xa gets the inverted data, while ya (declared below) gets the target variable (price_kr) that we want to predict. The model will learn to predict ya based on Xa.

ya = apartments["price_kr"]
# The "a" in "Xa" and "ya" helps distinguish the apartment variables from the digits and churn variables already in the file.

Xa = pd.get_dummies(Xa, dtype=int) # get_dummies() converts 'district' into numeric indicator columns. 6 in total (one for every district).

# print(Xa.shape)

# Split the data into training and test sets
Xa_train, Xa_test, ya_train, ya_test = train_test_split(
    Xa,
    ya,
    test_size=0.2,
    random_state=42
) # There is no stratify here because apartment price is continuous rather than a class label.

# Train the linear-regression baseline.
linear_model = LinearRegression()
linear_model.fit(Xa_train, ya_train)

linear_r2 = linear_model.score(Xa_test, ya_test) # For LinearRegression, .score() returns R².

# Build the first MLP pipeline
# (architecture: 12 inputs → 50 neurons → 50 neurons → 1 numeric output)
mlp_pipeline = make_pipeline(
    StandardScaler(),
    MLPRegressor(
        hidden_layer_sizes=(50, 50),
        max_iter=1000,
        random_state=42
    )
) # MLPRegressor is used because apartment price is a number. A distinction can be made, MLPClassifier for classes from MLPRegressor for numbers.

mlp_pipeline.fit(Xa_train, ya_train) # Tranining the MLPRegressor model on the training data.

mlp_r2 = mlp_pipeline.score(Xa_test, ya_test) # Generating R² for the MLPRegressor model on the test data.

# Because the target prices are measured in millions of kronor, this direct version may learn poorly or raise a convergence warning. That is why the exercise includes the hint to scale y. The next step is to build a second MLP pipeline that scales the target variable.

mlp_model = TransformedTargetRegressor(
    regressor=make_pipeline(
        StandardScaler(),
        MLPRegressor(
            hidden_layer_sizes=(50, 50),
            max_iter=5000,
            random_state=42
        )
    ),
    transformer=StandardScaler()
)

mlp_model.fit(Xa_train, ya_train)

mlp_r2 = mlp_model.score(Xa_test, ya_test)

print("Linear regression R²:", round(linear_r2, 3))


""" Linear regression has the higher test R². The neural network is more complex but does not perform better on this small tabular dataset. Therefore, linear regression is the better choice here. """