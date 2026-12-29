
import streamlit as st
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Budget History",
    page_icon="📚",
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


st.title("📚 Budget History")
st.write("View and analyse your previously saved budget records.")

st.divider()

# Connect to database
conn = sqlite3.connect('/content/smart_expense.db')

history = pd.read_sql_query(
    "SELECT * FROM budget_records ORDER BY id DESC",
    conn
)

conn.close()

if not history.empty:

    st.subheader("Saved Budget Records")

    st.dataframe(history, use_container_width=True)

    st.metric("Total Budget Records", len(history))

    st.divider()

    st.subheader("Budget vs Actual Expenses")

    chart_data = history[['monthly_budget', 'actual_expenses']]

    st.bar_chart(chart_data)

    st.subheader("Remaining Budget History")

    st.line_chart(history['remaining_budget'])

    st.success("Budget history loaded successfully!")

else:
    st.info("No budget records available yet.")

st.caption("Data source: SQLite Database")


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

