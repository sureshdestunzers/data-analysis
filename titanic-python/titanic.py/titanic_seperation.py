import pandas as pd

df = pd.read_csv("titanic.csv")

X = df.drop("Survived", axis=1)
y = df[["Survived"]]

X.to_csv("X_features.csv", index=False)
y.to_csv("y_target.csv", index=False)

