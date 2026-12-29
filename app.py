
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

st.set_page_config(
    page_title="Smart Expense Analysis",
    page_icon="💰",
    layout="wide"
)

@st.cache_data
def load_data():
    return pd.read_csv('/content/synthetic_personal_finance_dataset.csv')

@st.cache_resource
def load_model():
    return joblib.load('/content/smart_expense_prediction_model.pkl')

data = load_data()

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #EAF3FF;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}
[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #C7DBF5;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0 2px 5px rgba(0,0,0,0.04);
}
h1 {
    color: #16325C;
    font-weight: 700;
}
h2, h3 {
    color: #2563EB;
}
</style>
""", unsafe_allow_html=True)

# Header
st.title("💰 Smart Expense Analysis & Prediction System")

st.write(
    "Your personal financial analytics platform for understanding "
    "income, expenses, savings and spending patterns."
)

st.divider()

# Financial overview
st.subheader("📊 Financial Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Users",
    f"{len(data):,}"
)

col2.metric(
    "Average Monthly Income",
    f"${data['monthly_income_usd'].mean():,.2f}"
)

col3.metric(
    "Average Monthly Expenses",
    f"${data['monthly_expenses_usd'].mean():,.2f}"
)

col4.metric(
    "Average Savings",
    f"${data['savings_usd'].mean():,.2f}"
)

st.divider()

# Income vs Expenses
st.subheader("📈 Monthly Income vs Monthly Expenses")

fig, ax = plt.subplots(figsize=(10, 5))

sns.scatterplot(
    data=data,
    x='monthly_income_usd',
    y='monthly_expenses_usd',
    alpha=0.4,
    ax=ax
)

ax.set_xlabel("Monthly Income ($)")
ax.set_ylabel("Monthly Expenses ($)")
ax.set_title("Income and Expense Relationship")

st.pyplot(fig)
plt.close(fig)

st.divider()

# Employment analysis
st.subheader("👥 Employment Status Distribution")

employment = data['employment_status'].value_counts()

st.bar_chart(employment)

st.divider()

# Footer
st.markdown("""
<div style="text-align:center; padding:20px; color:#54749B;">
    <p><b>Smart Expense Analysis & Prediction System</b></p>
    <p>Developed using Python, Data Science and Machine Learning</p>
    <p>Data source: Synthetic Personal Finance Dataset</p>
</div>
""", unsafe_allow_html=True)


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

