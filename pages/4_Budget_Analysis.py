
import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(
    page_title="Budget Analysis",
    page_icon="💰",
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


DB_PATH = '/content/smart_expense.db'

def save_budget(income, budget, expenses, remaining, savings):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO budget_records
        (monthly_income, monthly_budget, actual_expenses,
         remaining_budget, savings)
        VALUES (?, ?, ?, ?, ?)
    """, (income, budget, expenses, remaining, savings))

    conn.commit()
    conn.close()


st.title("💰 Personal Budget Analysis")
st.write("Manage your monthly budget and track your expenses.")

st.divider()

st.subheader("Enter Your Financial Details")

with st.form("budget_form"):

    col1, col2 = st.columns(2)

    with col1:
        income = st.number_input(
            "Monthly Income ($)", min_value=0.0, value=4000.0
        )
        budget = st.number_input(
            "Monthly Budget ($)", min_value=0.0, value=3000.0
        )

    with col2:
        expenses = st.number_input(
            "Actual Monthly Expenses ($)", min_value=0.0, value=2500.0
        )

    submitted = st.form_submit_button(
        "Analyze My Budget",
        use_container_width=True
    )

if submitted:

    remaining = budget - expenses
    savings = income - expenses

    # Save record in SQLite
    save_budget(income, budget, expenses, remaining, savings)

    st.success("Budget analysis completed and record saved successfully!")

    st.divider()
    st.subheader("📊 Budget Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric("Monthly Budget", f"${budget:,.2f}")
    col2.metric("Actual Expenses", f"${expenses:,.2f}")
    col3.metric("Remaining Budget", f"${remaining:,.2f}")

    col1, col2 = st.columns(2)

    col1.metric("Monthly Income", f"${income:,.2f}")
    col2.metric("Income After Expenses", f"${savings:,.2f}")

    if budget > 0:
        usage = (expenses / budget) * 100

        st.subheader("📈 Budget Usage")
        st.progress(min(usage / 100, 1.0))
        st.write(f"Budget used: {usage:.2f}%")
    else:
        usage = 0
        st.warning("Enter a budget greater than zero to track usage.")

    st.subheader("💡 Budget Recommendations")

    if expenses > income:
        st.warning("Your expenses are higher than your income.")
    elif remaining < 0:
        st.warning("You have exceeded your monthly budget.")
    elif usage >= 80:
        st.info("You have used at least 80% of your budget.")
    else:
        st.success("You are within your planned budget.")

    if savings > 0:
        st.write(f"You have ${savings:,.2f} remaining after expenses.")
    else:
        st.write("You have no income remaining after expenses.")

    if budget > income:
        st.info("Your planned budget is higher than your income.")

    st.caption("Budget recommendations are generated using simple rules.")

# Display saved budget history
st.divider()
st.subheader("📁 Saved Budget History")

conn = sqlite3.connect(DB_PATH)

history = pd.read_sql_query(
    "SELECT * FROM budget_records ORDER BY id DESC",
    conn
)

conn.close()

if not history.empty:
    st.dataframe(history, use_container_width=True)
    st.write(f"Total saved records: {len(history)}")
else:
    st.info("No budget records saved yet.")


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

