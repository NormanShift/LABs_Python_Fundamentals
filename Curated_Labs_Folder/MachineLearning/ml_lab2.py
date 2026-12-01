from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

DATA = Path(__file__).parent
apartments = pd.read_csv(DATA / "data/apartments.csv")
churn = pd.read_csv(DATA / "data/churn.csv")

apartments.head()
apartments.shape

#----
# e1:

y = apartments['price_kr']

X = apartments.drop(columns="price_kr")
X = pd.get_dummies(X, dtype=int)

print(X.columns.tolist())

#----
# e2:

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42) # 20% for testing, 80% for training.

print(len(X_train), len(X_test))

# All four shapes printed out. Training set has 80% of the data, test set 20% of the data.
print(X_train.shape)
print(X_test.shape)
print(y_train.shape)
print(y_test.shape)

#----
# e3:

reg = LinearRegression()
reg.fit(X_train, y_train)

score = reg.score(X_test, y_test)

print(round(score, 3))
