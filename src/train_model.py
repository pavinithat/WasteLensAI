import pandas as pd
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# 1. Load dataset
df = pd.read_csv("data/enriched_waste_records.csv")

# 2. Clean column values
df.columns = df.columns.str.strip()

for col in ["Category", "Location", "Waste_Description",
            "Color", "Source", "Condition"]:
    df[col] = df[col].astype(str).str.strip()

df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df = df.dropna()

# 3. Select input features and target
X = df[[
    "Location",
    "Quantity",
    "Waste_Description",
    "Color",
    "Source",
    "Condition"
]]

y = df["Category"]

# 4. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# 5. Prepare feature processing
preprocessor = ColumnTransformer(
    transformers=[
        ("location", OneHotEncoder(handle_unknown="ignore"),
         ["Location"]),

        ("description", TfidfVectorizer(),
         "Waste_Description"),

        ("categorical", OneHotEncoder(handle_unknown="ignore"),
         ["Color", "Source", "Condition"]),

        ("quantity", "passthrough", ["Quantity"])
    ]
)

# 6. Create machine learning pipeline
model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=200,
        random_state=42,
        class_weight="balanced"
    ))
])

# 7. Train model
print("Training WasteLensAI model...")
model.fit(X_train, y_train)

# 8. Make predictions
y_pred = model.predict(X_test)

# 9. Evaluate model
print("\nMODEL ACCURACY:")
print(accuracy_score(y_test, y_pred))

print("\nCLASSIFICATION REPORT:")
print(classification_report(y_test, y_pred, zero_division=0))

print("\nCONFUSION MATRIX:")
print(confusion_matrix(y_test, y_pred))

# 10. Save trained model
os.makedirs("model", exist_ok=True)

joblib.dump(model, "model/waste_category_model.pkl")

print("\nModel saved successfully!")