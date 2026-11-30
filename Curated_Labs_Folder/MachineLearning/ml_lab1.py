# Machine Learning - Day 1 - Exercise: First steps in machine learning

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import sklearn
from sklearn.linear_model import LinearRegression

DATA = Path(__file__).parent # the folder this .py file is in
df = pd.read_csv(DATA / "data/apartments.csv")

#----
# e1:
# Getting versions for scikit and pandas.
print("scikit-learn version:", sklearn.__version__)
print("pandas version:", pd.__version__)

# ----
# e2:
df.head()

df.shape

#----
# e3:
df.describe().round(2)

#----
# e4:
df.groupby(['district']).mean().sort_values(by='price_kr').round(2)

#----
# e5 - Predict price_kr (written answer):
""" For label Y I would use price_kr. I would chose 'area_m2', 'distance_center_km' and 'montly_fee_kr' as feature (X).
Regression, because, we are asking for a numerical value, price in kr for an apartment."""

#----
# e6:
"""
6a. Temperature is a number (ex. 12C).
Supervised learning, regression.

6b. Supervised, classification.
Spam and not spam are categories.

6c. Unsupervised, classification.
With labels lacking, tha model finds groups on it's own.

6d. Supervised, regression.
Minutes is a numerical unit.

6e. Supervised, classification.
Cat and Dog are categories.

6f. Unsupervised, classification.
No labels. Model finds anomalies independently.
# """

#----
# e7:
plt.scatter(df["area_m2"], df["price_kr"])

plt.xlabel("Area (m²)")
plt.ylabel("Price (kr)")
plt.title("Apartment price compared with area")

plt.show()

""" The pointcloud is moving up towards the right. Larger apartments tend to cost more. The spread shows that area is not the only factor affecting price. """

#----
# e8:
X = df[["area_m2"]] # Scikit-learn expects a 2D table (double brackets) on the horizontal axis.
y = df["price_kr"]

model = LinearRegression()
model.fit(X, y)

print("Coefficient:", model.coef_)
print("Intercept:", model.intercept_)

""" The coefficient means that each (1) additional m2 increases the predicted price per unit or apartment by approximately 38,000 kr. (linear function or "rise over run") """

#----
# e9:
apartment_70 = pd.DataFrame({"area_m2": [70]})

predicted_price = model.predict(apartment_70)

print("Predicted price:", predicted_price[0], "kr")

#----
# e10:
new_apartments = pd.DataFrame({
    "area_m2": [30, 70, 120]
})

predictions = model.predict(new_apartments)

for area, price in zip(new_apartments["area_m2"], predictions):
    print(f"{area} m²: {price:,.0f} kr")

""" The difference matches the coefficient. An increase of 50 m² increases the predicted price by about 50 × 38,172 = 1.9 million kr. """

#----
# e11:

# Select two features and the label
X_two = df[["area_m2", "distance_center_km"]]
y = df["price_kr"]

# Create and train a new model
model_two = LinearRegression()
model_two.fit(X_two, y)

# Create two apartments with equal area but different distances
apartments_to_predict = pd.DataFrame({
    "area_m2": [70, 70],
    "distance_center_km": [1, 8]
})

# Predict their prices
predictions_two = model_two.predict(apartments_to_predict)

print(f"70 m², 1 km from centre: {predictions_two[0]:,.0f} kr")
print(f"70 m², 8 km from centre: {predictions_two[1]:,.0f} kr")

# Calculate the difference
difference = predictions_two[0] - predictions_two[1]

print(f"Difference: {difference:,.0f} kr")


""" The apartment 8 km from the centre is predicted to be approximately 789,000 kr cheaper than the apartment 1 km away. """

#-----------------------------------------