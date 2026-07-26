import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

# Load dataset
df = pd.read_csv("data/patient.csv")

# Date conversion
df["confirmed_date"] = pd.to_datetime(df["confirmed_date"])
df["released_date"] = pd.to_datetime(df["released_date"])

# Feature Engineering
df["age"] = 2020 - df["birth_year"]

df["recovery_days"] = (
    df["released_date"] - df["confirmed_date"]
).dt.days

# Keep valid records
recovery_df = df.dropna(
    subset=["age", "recovery_days"]
)

print("Training Records:", len(recovery_df))

# Features and target
X = recovery_df[["age"]]
y = recovery_df["recovery_days"]

# Train model
model = LinearRegression()
model.fit(X, y)

# Save model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model saved successfully!")

from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

pred = model.predict(X_test)

print("MAE:", mean_absolute_error(y_test, pred))
print("R2 Score:", r2_score(y_test, pred))