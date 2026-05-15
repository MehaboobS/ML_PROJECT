Heart Disease Prediction System

A machine learning-based web application that predicts the likelihood of heart disease using patient medical attributes. The system integrates a trained Gaussian Naïve Bayes model with a FastAPI backend and an interactive frontend built using HTML, CSS, and JavaScript.

🚀 Project Overview

This project aims to provide an easy-to-use interface where users can input medical parameters and receive real-time predictions about heart disease risk.

🔍 Input Features:
Age
Blood Pressure (trestbps)
Cholesterol (chol)
Maximum Heart Rate (thalch)
ST Depression (oldpeak)
Chest Pain Type
ECG Results
Exercise Induced Angina
Number of Major Vessels
Thalassemia
🧠 Machine Learning Pipeline

The model was developed using the following steps:

Data preprocessing (handling missing values)
One-hot encoding of categorical features
SMOTE for class imbalance handling
Polynomial feature engineering
Feature scaling using StandardScaler
Power transformation for normalization
Feature selection using Recursive Feature Elimination (RFE)
Hyperparameter tuning using GridSearchCV
Final model: Gaussian Naïve Bayes
📊 Model Performance
Accuracy: 86.67%
F1-Score (Macro): 0.8629
Optimal Features Selected: 7
🌐 Web Application
🔹 Frontend
Built using HTML, CSS, JavaScript
Interactive UI with:
Sliders for numerical inputs
Dropdowns for categorical inputs
User-friendly and responsive design
🔹 Backend
Built using FastAPI
Provides /predict endpoint
Loads trained model (final.pkl)
Returns prediction and probability
📘 Google Colab Notebook

Model training and experimentation:

👉 https://colab.research.google.com/drive/1pC3QB17Q7XCE84u1tAF6GgWiUw897YXI

📂 Project Structure
project/
│
├── backend/
│   ├── main.py
│   ├── custom_transformers.py
│   ├── final.pkl
│   └── static/
│       ├── index.html
│       ├── style.css
│       └── script.js
│
├── notebook/
│   └── model_training.ipynb
│
└── README.md
⚙️ Installation & Setup
1️⃣ Clone the Repository
git clone <your-repo-url>
cd project
2️⃣ Install Dependencies
pip install fastapi uvicorn pandas scikit-learn imbalanced-learn joblib
3️⃣ Run Backend Server
uvicorn main:app --reload
4️⃣ Open Application
http://127.0.0.1:8000
📡 API Endpoint
POST /predict
Sample Input:
{
  "age": 41,
  "trestbps": 120,
  "chol": 157,
  "thalch": 182,
  "oldpeak": 0.0,
  "sex_Male": 1,
  "cp_atypical_angina": 1,
  "cp_non_anginal": 0,
  "cp_typical_angina": 0,
  "fbs_True": 0,
  "restecg_normal": 1,
  "restecg_st_t_wave_abnormality": 0,
  "exang_True": 0,
  "slope_flat": 0,
  "slope_upsloping": 1,
  "ca_1_0": 0,
  "ca_2_0": 0,
  "ca_3_0": 0,
  "thal_normal": 1,
  "thal_reversable_defect": 0
}
🌟 Key Features
Interactive and user-friendly UI
Real-time prediction system
Probability-based output
Lightweight FastAPI backend
End-to-end ML pipeline integration
🔮 Future Improvements
Deploy on cloud platforms (Render, Vercel)
Add graphical risk visualization
Improve model using advanced algorithms
Mobile-responsive UI enhancements
👨‍💻 Author

Mehaboob S

