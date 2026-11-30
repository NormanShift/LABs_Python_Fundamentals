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


