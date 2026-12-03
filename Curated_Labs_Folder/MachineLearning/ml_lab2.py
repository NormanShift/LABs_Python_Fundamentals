from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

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

#----
# e4:

coefficients = pd.Series(reg.coef_, index=X.columns)

print(coefficients.round())

""" A balcony adds approximately 146000 kr to the predicted price.
Each additional kilometre from the centre reduces the predicted price by approximately 109000 kr, all else being equal. """

#----
# e5:

# Exercise 5
# The outer square brackets are important. The dictionary {...} describes one apartment, while the list [...] tells pandas that it represents one row in the DataFrame. If you forget the outer square brackets, pandas will think you are trying to create a DataFrame with multiple rows, and it will throw an error.
new_apartment = pd.DataFrame([{
    "area_m2": 65,
    "rooms": 3,
    "floor": 2,
    "year_built": 1995,
    "distance_center_km": 1.8,
    "balcony": 1,
    "monthly_fee_kr": 3500,
    "district_Centrum": 0,
    "district_Eriksberg": 0,
    "district_Gottsunda": 0,
    "district_Luthagen": 1,
    "district_Sävja": 0
}])

new_apartment.head()

# new_apartment = new_apartment[X.columns]

prediction = reg.predict(new_apartment)

print(round(prediction[0]), "kr")

# print(round(prediction[0], -3), "kr". Can be used if rounding to the nearest thousand is desired.

#----
# e6:

print(churn["churned"].value_counts())

# 834 customers stayed.
# 166 customers churned.

print(churn["churned"].value_counts(normalize=True) * 100)
# Same as above, but in percentage form:
# 83.4% stayed
# 16.6% churned

#----
# e7:

Xc = churn.drop(columns=["customer_id", "churned"]) # Features
yc = churn["churned"] # Label (y is the correct answer, the thing we are trying to predict)

Xc_train, Xc_test, yc_train, yc_test = train_test_split(
    Xc,
    yc,
    test_size=0.2,
    random_state=42,
    stratify=yc
)

log = LogisticRegression(max_iter=1000)
log.fit(Xc_train, yc_train)

accuracy = log.score(Xc_test, yc_test)

print(round(accuracy, 3))

#----
# e8:

probabilities = log.predict_proba(Xc_test[:5])
predictions = log.predict(Xc_test[:5])

print(probabilities.round(2))
print(predictions)

""" Each row from predict_proba contains: [probability of staying, probability of churning]. The prediction is 1 when the probability of churning is greater than 0.5. Otherwise, the prediction is 0. """

#----
# e9:

tree = DecisionTreeClassifier(
    max_depth=3,
    random_state=42
)

tree.fit(Xc_train, yc_train)

tree_accuracy = tree.score(Xc_test, yc_test)

print("Decision tree accuracy:", round(tree_accuracy, 3))
print("Logistic regression accuracy:", round(accuracy, 3))

""" The logistic regression has an accuracy of about 0.860. The decision tree has an accuracy of about 0.855. Their performance is almost the same, although logistic regression is slightly more accurate on this test set. """

#----
# e10:

tree_text = export_text(tree, feature_names=list(Xc.columns))

print(tree_text)

""" The tree first asks whether days_since_last_order is less than or equal to 185.5. This makes sense because a customer who has not ordered for a long time may be more likely to have left the webshop. """

#----
# e11 - Unsupervised learning:

Xk = churn[["orders_last_year", "avg_order_value"]]

scaler = StandardScaler()
Xk_scaled = scaler.fit_transform(Xk)

kmeans = KMeans(
    n_clusters=3,
    n_init=10,
    random_state=42
)

churn["group"] = kmeans.fit_predict(Xk_scaled)

group_summary = churn.groupby("group").agg(
    customers=("customer_id", "count"),
    avg_orders=("orders_last_year", "mean"),
    avg_order_value=("avg_order_value", "mean"),
    churn_rate=("churned", "mean")
)

print(group_summary.round(2))

""" Group 0 is the few-orders group because it has the lowest average number of orders. It also has the highest churn rate.
Group 1 is the many-orders group because it has the highest average number of orders.
Group 2 is the big-orders group because it has the highest average order value, at approximately 960 kr per order.
The group numbers themselves have no ranking or inherent meaning. They are only labels assigned by K-means. """