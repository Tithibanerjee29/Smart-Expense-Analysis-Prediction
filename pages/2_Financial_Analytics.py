
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="Financial Analytics",
    page_icon="📊",
    layout="wide"
)


st.markdown("""
<style>
.stApp {
    background-color: #EAF3FF;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1 {
    color: #16325C;
    font-weight: 700;
}

h2, h3 {
    color: #2563EB;
}

[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #C7DBF5;
    padding: 18px;
    border-radius: 14px;
}

.stButton > button,
.stFormSubmitButton > button {
    background-color: #2563EB;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 20px;
    font-weight: 600;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background-color: #1D4ED8;
    color: white;
}

[data-testid="stDataFrame"] {
    background-color: white;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():
    return pd.read_csv('/content/synthetic_personal_finance_dataset.csv')

data = load_data()

st.title("📊 Financial Analytics Dashboard")
st.write("Explore income, expenses, savings and loan patterns.")

st.divider()

# Income Distribution
st.subheader("Monthly Income Distribution")

fig, ax = plt.subplots(figsize=(10, 4))
sns.histplot(data=data, x='monthly_income_usd', bins=30, kde=True, ax=ax)
ax.set_xlabel("Monthly Income ($)")
ax.set_ylabel("Number of Users")
st.pyplot(fig)
plt.close(fig)

# Expense Distribution
st.subheader("Monthly Expense Distribution")

fig, ax = plt.subplots(figsize=(10, 4))
sns.histplot(data=data, x='monthly_expenses_usd', bins=30, kde=True, ax=ax)
ax.set_xlabel("Monthly Expenses ($)")
ax.set_ylabel("Number of Users")
st.pyplot(fig)
plt.close(fig)

# Savings Distribution
st.subheader("Savings Distribution")

fig, ax = plt.subplots(figsize=(10, 4))
sns.histplot(data=data, x='savings_usd', bins=30, kde=True, ax=ax)
ax.set_xlabel("Savings ($)")
ax.set_ylabel("Number of Users")
st.pyplot(fig)
plt.close(fig)

st.divider()

# Expenses by Employment Status
st.subheader("Average Expenses by Employment Status")

employment_expenses = (
    data.groupby('employment_status')['monthly_expenses_usd']
    .mean()
    .sort_values(ascending=False)
)

st.bar_chart(employment_expenses)

# Loan Distribution
st.subheader("Loan Distribution")

loan_counts = data['has_loan'].value_counts()

fig, ax = plt.subplots(figsize=(6, 4))
ax.pie(
    loan_counts,
    labels=loan_counts.index,
    autopct='%1.1f%%',
    startangle=90
)
ax.set_title("Users With and Without Loans")
st.pyplot(fig)
plt.close(fig)

st.caption("Data source: Synthetic Personal Finance Dataset")


# ===== PROFESSIONAL SIDEBAR =====
st.sidebar.markdown("""
<div style="text-align:center; padding:15px 5px;">
    <div style="font-size:42px;">💰</div>
    <h2 style="color:#2563EB; margin-bottom:5px;">
        Smart Finance
    </h2>
    <p style="font-size:12px; color:#54749B;">
        Expense Analysis & Prediction System
    </p>
</div>
<hr style="border:1px solid #C7DBF5;">
""", unsafe_allow_html=True)

st.sidebar.markdown("### 📌 About Project")
st.sidebar.caption(
    "Analyze financial profiles, estimate monthly expenses, "
    "identify unusual patterns and manage budgets."
)

st.sidebar.markdown("### 🛠️ Technologies")
st.sidebar.markdown("""
- Python
- Pandas & NumPy
- Scikit-learn
- XGBoost
- Streamlit
- SQLite
""")

st.sidebar.markdown("---")
st.sidebar.caption("🎓 Academic Data Science & ML Project")
st.sidebar.caption("Version 1.0")
# ===== END SIDEBAR =====

