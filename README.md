♻️ WasteLensAI

AI-Powered Waste Classification and Analytics System

WasteLensAI is a machine learning-based waste classification and analytics application developed using Python and Streamlit.
The project helps users explore different waste categories, predict waste types using a trained machine learning model, analyze waste data through visualizations, and maintain prediction history.
The main goal of this project is to support better waste segregation and promote data-driven waste management.

📌 Problem Statement:

Improper waste segregation is a major environmental challenge. Different types of waste require different handling and disposal methods. Manual classification and analysis can be time-consuming.

WasteLensAI aims to make waste classification and data analysis easier by using machine learning and an interactive dashboard.

🎯 Project Objectives:

- Develop a machine learning model for waste category prediction.
- Analyze waste records and quantities.
- Display waste-related information using charts and visualizations.
- Provide an interactive dashboard for users.
- Maintain prediction history for future reference.
- Support better understanding of waste management data.

✨ Key Features:

1. Dashboard

- Displays an overview of waste records.
- Shows important statistics and visualizations.
- Provides an easy-to-use interface.

2. Explore Categories

- Explore different waste categories.
- View category-related information.

3. Waste Prediction

- Predicts waste categories using a trained machine learning model.
- Displays the prediction result clearly.

4. Prediction History

- Stores previous prediction records.
- Displays saved prediction details.
- Allows users to download prediction history as a CSV file.

5. Data Analytics

- Visualizes waste category distribution.
- Displays waste quantity analysis.
- Helps users understand waste data through charts.

🛠️ Technologies Used:

Technology          Purpose
  1.Python          Main programming language
  2.Pandas          Data handling and analysis
  3.Scikit-learn    Machine learning
  4.Streamlit       Interactive web application
  5.Matplotlib      Data visualization
  6.Joblib          Saving and loading the trained model

📂 Project Structure:

WASTELENS_AI/
│
├── assets/
│   └── waste_background.jpg
│
├── data/
│   └── enriched_waste_records.csv
│
├── model/
│   └── waste_category_model.pkl
│
├── outputs/
│   ├── average_quantity.png
│   ├── category_distribution.png
│   ├── condition_distribution.png
│   ├── prediction_history.csv
│   └── source_distribution.png
|
├── src/
│   ├── predict_waste.py
│   ├── train_model.py
│   └── visualize_enriched_data.py
│__ screenschots/
|   ├── dashboard_bottom.png
│   ├── dashboard_charts.png
│   ├── dashboard_top.png
│   ├── prediction_history.png
│   └── explore_categories.png
|  
├── app.py
├── README.md
└── requirements.txt

🤖 Machine Learning Model

WasteLensAI uses a machine learning model to predict waste categories based on the input features provided by the user.

Model Details

- Model Type: Machine Learning Classification
- Model File: "waste_category_model.pkl"
- Target Variable: Waste Category
- Training Script: "src/train_model.py"
- Prediction Script: "src/predict_waste.py"

Waste Categories

The project works with the following waste categories:

- Plastic
- Paper
- Glass
- Electronic Waste
- Medical Waste
- Food Waste
- Wire

Model Evaluation

Model performance should be measured using appropriate test data.

Evaluation metrics include:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

🤖 Machine Learning Model

WasteLensAI uses a machine learning model to predict waste categories based on the input features provided by the user.

Model Details

- Model Type: Machine Learning Classification
- Model File: "waste_category_model.pkl"
- Target Variable: Waste Category
- Training Script: "src/train_model.py"
- Prediction Script: "src/predict_waste.py"

Waste Categories

The project works with the following waste categories:

- Plastic
- Paper
- Glass
- Electronic Waste
- Medical Waste
- Food Waste
- Wire

Model Evaluation

Model performance should be measured using appropriate test data.

Evaluation metrics include:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

🤖 Machine Learning Model

WasteLensAI uses a machine learning model to predict waste categories based on the input features provided by the user.

Model Details

- Model Type: Machine Learning Classification
- Model File: "waste_category_model.pkl"
- Target Variable: Waste Category
- Training Script: "src/train_model.py"
- Prediction Script: "src/predict_waste.py"

Waste Categories

The project works with the following waste categories:

- Plastic
- Paper
- Glass
- Electronic Waste
- Medical Waste
- Food Waste
- Wire

Model Evaluation

Model performance should be measured using appropriate test data.

Evaluation metrics include:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

⚠️ Limitations

- Prediction performance depends on the quality of the training dataset.
- The model requires further validation using real-world waste records.
- The current system uses input-based waste classification rather than direct camera-based recognition.

🔮 Future Enhancements

- Image-based waste classification.
- Real-time waste detection using a camera.
- Improved model performance with verified datasets.
- Location-based waste analytics.
- Integration with smart waste management systems.

👩‍💻 Author

Pavinitha T

B.Tech – Artificial Intelligence and Data Science

SNS College of Technology

- GitHub: Add your GitHub profile link
- LinkedIn: