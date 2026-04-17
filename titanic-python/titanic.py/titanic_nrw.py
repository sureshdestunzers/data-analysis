# titanic_knn_fixed.py
import pandas as pd
import numpy as np 



from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix, classification_report

# =======================
# Load dataset
# =======================
titanic = pd.read_csv("titanic.csv")

# =======================
# Data cleanup
# =======================
cols = ["Survived", "Pclass", "Sex", "Age", "SibSp", "Parch", "Fare", "Embarked"]
titanic_clean = titanic[cols].copy()

# Impute Age with median, Embarked with "S" (same as R code)
titanic_clean["Age"] = titanic_clean["Age"].fillna(titanic_clean["Age"].median())
titanic_clean["Embarked"] = titanic_clean["Embarked"].fillna("S")

# Encode Sex: male = 1, others = 0  (as.numeric(Sex == "male"))
titanic_clean["Sex"] = (titanic_clean["Sex"] == "male").astype(int)

# Encode Embarked as numeric factor with levels C, Q, S -> 1, 2, 3
embarked_mapping = {"C": 1, "Q": 2, "S": 3}
titanic_clean["Embarked"] = titanic_clean["Embarked"].map(embarked_mapping).astype(float)

# --- Important: impute any remaining numeric NaNs before scaling ---
# (e.g. Fare sometimes can have NaN in other variants of the dataset)
numeric_cols = ["Survived", "Age", "SibSp", "Parch", "Fare", "Sex", "Embarked"]  # feature numeric set (Pclass will be target)
# If any numeric column still has NaNs, fill with column median
for col in numeric_cols:
    if titanic_clean[col].isna().any():
        med = titanic_clean[col].median(skipna=True)
        titanic_clean[col] = titanic_clean[col].fillna(med)

# =======================
# Train-test split (80/20, stratified, seed 42)
# =======================
train, test = train_test_split(
    titanic_clean,
    test_size=0.2,
    random_state=42,
    stratify=titanic_clean["Pclass"]
)

print("Total rows:", len(titanic_clean))
print("Train rows:", len(train))
print("Test rows:", len(test))

# Separate features and target
feature_cols = [c for c in titanic_clean.columns if c != "Pclass"]
train_x = train[feature_cols].copy()
train_y = train["Pclass"].copy()
test_x = test[feature_cols].copy()
test_y = test["Pclass"].copy()

# === Diagnostics: check for NaNs BEFORE scaling ===
print("NaNs in train_x before scaling:", train_x.isna().sum().sum())
print("NaNs per column (train):\n", train_x.isna().sum())

# =======================
# Centering and scaling (scale after imputing)
# =======================
scaler = StandardScaler()

# Fit scaler on train (which is already imputed), transform both
train_x_scaled = pd.DataFrame(scaler.fit_transform(train_x), columns=feature_cols, index=train.index)
test_x_scaled = pd.DataFrame(scaler.transform(test_x), columns=feature_cols, index=test.index)

# Final safety check: if any NaNs still present (should be zero)
print("Number of NaNs in train_x_scaled:", train_x_scaled.isna().sum().sum())
print("Number of NaNs in test_x_scaled:", test_x_scaled.isna().sum().sum())

# If still NaNs (extremely unlikely now), impute scaled values using train medians (fallback)
if train_x_scaled.isna().sum().sum() > 0:
    for col in train_x_scaled.columns:
        if train_x_scaled[col].isna().any():
            med_val = train_x_scaled[col].median(skipna=True)
            train_x_scaled[col] = train_x_scaled[col].fillna(med_val)
if test_x_scaled.isna().sum().sum() > 0:
    for col in test_x_scaled.columns:
        if test_x_scaled[col].isna().any():
            med_val = train_x_scaled[col].median(skipna=True)
            test_x_scaled[col] = test_x_scaled[col].fillna(med_val)

# =======================
# KNN model
# =======================
k = 10
knn = KNeighborsClassifier(n_neighbors=k)
knn.fit(train_x_scaled, train_y)
print("knn" , knn.fit(train_x_scaled, train_y))

pred_knn = knn.predict(test_x_scaled)
print("KNN Predictions:\n", pred_knn)
# =======================
# Confusion matrix (similar to caret::confusionMatrix)
# =======================
cm = confusion_matrix(test_y, pred_knn)
print("Confusion Matrix:\n", cm)

print("\nClassification Report:\n")
print(classification_report(test_y, pred_knn))
