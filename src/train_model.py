"""import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib
import numpy as np

df = pd.read_csv("data/insurance_data.csv")

# transformer smoker en variable numérique
df["smoker"] = df["smoker"].map({"yes":1, "no":0})

X = df[["age","bmi","children","smoker"]]
y = df["charges"]

model = LinearRegression()
model.fit(X,y)

joblib.dump(model,"models/model.pkl")"""


import pandas as pd
from sklearn.linear_model import Ridge
import joblib

df = pd.read_csv("data/insurance_data.csv")

X = df[["age","sex","bmi","children","smoker","region"]]
y = df["charges"]

# encoder variables catégorielles
X = pd.get_dummies(X, drop_first=True)

model = Ridge(alpha=1.0)

model.fit(X, y)

joblib.dump(model,"models/model.pkl")
joblib.dump(X.columns,"models/columns.pkl")
