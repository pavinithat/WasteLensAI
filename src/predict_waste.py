import pandas as pd
import joblib

# Load trained model
model = joblib.load("model/waste_category_model.pkl")

print("===== WasteLensAI Prediction System =====")

# Get user input
location = input("Enter location: ")
quantity = float(input("Enter waste quantity: "))
description = input("Enter waste description: ")
color = input("Enter waste color: ")
source = input("Enter waste source: ")
condition = input("Enter waste condition: ")

# Prepare input data
new_waste = pd.DataFrame([{
    "Location": location,
    "Quantity": quantity,
    "Waste_Description": description,
    "Color": color,
    "Source": source,
    "Condition": condition
}])

# Predict category
prediction = model.predict(new_waste)

print("\n===== PREDICTION RESULT =====")
print("Predicted Waste Category:", prediction[0])