# Smart Expense Analysis & Prediction System 💰

An intelligent financial analytics application that uses **Data Science and Machine Learning** to analyze personal financial profiles, predict monthly expenses, identify unusual financial patterns, and provide useful budgeting insights.

The project combines machine learning models with an interactive Streamlit dashboard to make financial analysis easier to understand.

## 🚀 Project Overview

Managing personal finances requires understanding income, expenses, savings, and loans. This project aims to simplify financial analysis by using machine learning techniques to estimate monthly expenses and identify unusual financial profiles.

Users can explore financial data through interactive visualizations, receive expense predictions, analyze financial patterns, and manage budget records.

## ✨ Key Features

- **Financial Overview Dashboard:** Displays important financial statistics and visualizations.
- **Monthly Expense Prediction:** Estimates monthly expenses using a trained XGBoost regression model.
- **Financial Analytics:** Explores income, expenses, savings, and other financial attributes.
- **Unusual Profile Detection:** Uses Isolation Forest to identify unusual financial profiles.
- **Budget Analysis:** Compares monthly income, budget, and actual expenses.
- **Budget History:** Stores and displays previously saved budget records using SQLite.

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn, XGBoost |
| Web Framework | Streamlit |
| Database | SQLite |
| Model Storage | Joblib |

## 🤖 Machine Learning Algorithms

The project uses the following algorithms:

1. **XGBoost Regressor:** Predicts monthly expenses based on financial profile information.
2. **Random Forest Regressor:** Used as a regression model for comparison.
3. **K-Means Clustering:** Groups financial profiles based on selected financial attributes.
4. **Isolation Forest:** Detects unusual financial profiles.

### Model Performance

The tuned XGBoost model achieved the following results on the test dataset:

| Evaluation Metric | Result |
|---|---:|
| MAE | 598.07 |
| RMSE | 771.25 |
| R² Score | 0.6886 |

These results indicate that the model explains approximately 68.86% of the variation in the test-set monthly expense values.

## 📊 Dataset Information

- Dataset: Synthetic Personal Finance Dataset
- Total Records: 32,424
- Total Features: 20
- Target Variable: `monthly_expenses_usd`

The dataset contains financial profile information such as:

- Age and education level
- Employment status and job title
- Monthly income and expenses
- Savings
- Loan information
- Monthly EMI
- Credit score
- Region

**Note:** This project uses synthetic data for academic and learning purposes. It does not use real bank accounts or real customer transaction records.

## 📁 Project Structure

```text
Smart-Expense-Analysis-Prediction/
│
├── app.py
│
├── pages/
│   ├── 1_Expense_Prediction.py
│   ├── 2_Financial_Analytics.py
│   ├── 3_Unusual_Profile_Detection.py
│   ├── 4_Budget_Analysis.py
│   └── 5_Budget_History.py
│
├── smart_expense_prediction_model.pkl
├── isolation_forest_model.pkl
├── anomaly_scaler.pkl
│
├── synthetic_personal_finance_dataset.csv
├── Smart_Expense_Analysis_Prediction.ipynb
│
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Tithibanerjee29/Smart-Expense-Analysis-Prediction.git
```

### 2. Navigate to the Project Folder

```bash
cd Smart-Expense-Analysis-Prediction
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
streamlit run app.py
```

### 5. Open the Application

Streamlit will provide a local URL in your terminal. Open that URL in your browser to explore the dashboard.

## 📈 Application Modules

The application contains six main sections:

1. Home Dashboard
2. Expense Prediction
3. Financial Analytics
4. Unusual Profile Detection
5. Budget Analysis
6. Budget History

## 🔮 Future Improvements

- Integration with real financial datasets.
- More advanced expense prediction models.
- Improved model accuracy through feature engineering and experimentation.
- More detailed financial reports and insights.
- Cloud deployment for wider accessibility.

## 🎯 Project Objective

The main objective is to demonstrate how Data Science and Machine Learning can be applied to personal financial analysis through an interactive web application.

## 👩‍💻 Author

**Tithi Banerjee**

B.Tech – Computer Science and Engineering  
Techno India University

GitHub: [Tithibanerjee29](https://github.com/Tithibanerjee29)
