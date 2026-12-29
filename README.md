# Smart Expense Analysis & Prediction System

## Project Description
A Data Science and Machine Learning application that analyzes personal financial data, predicts monthly expenses, detects unusual financial profiles, and provides budgeting insights.

## Features
- Financial Overview Dashboard
- Monthly Expense Prediction
- Financial Analytics and Visualization
- Unusual Financial Profile Detection
- Budget Analysis
- Budget History

## Technologies Used
- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- XGBoost
- Streamlit
- SQLite

## Machine Learning Algorithms
1. XGBoost Regression
2. Random Forest Regression
3. K-Means Clustering
4. Isolation Forest

## Model Performance
Final tuned XGBoost model:
- MAE: 598.07
- RMSE: 771.25
- R2 Score: 0.6886

## Dataset
Synthetic personal finance dataset containing 32,424 financial profiles.

## Project Structure
- app.py
- pages/
- smart_expense_prediction_model.pkl
- isolation_forest_model.pkl
- anomaly_scaler.pkl
- synthetic_personal_finance_dataset.csv
- requirements.txt
- README.md

## How to Run
1. Install dependencies using: pip install -r requirements.txt
2. Start the application using: streamlit run app.py

## Future Scope
- Integration with real financial data
- Improved expense prediction
- Better financial recommendations
- Cloud database integration

## Developed By
Tithi Banerjee

B.Tech Computer Science and Engineering
Techno India University
