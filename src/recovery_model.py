import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

df = pd.read_csv("data/patient.csv")

# Feature Engineering
df["confirmed_date"] = pd.to_datetime(df["confirmed_date"])
df["released_date"] = pd.to_datetime(df["released_date"])

df["age"] = 2020 - df["birth_year"]

df["recovery_days"] = (
    df["released_date"] -
    df["confirmed_date"]
).dt.days

recovery_df = df.dropna(
    subset=["age", "recovery_days"]
)

X = recovery_df[["age"]]
y = recovery_df["recovery_days"]

model = LinearRegression()
model.fit(X, y)

with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model Saved Successfully")