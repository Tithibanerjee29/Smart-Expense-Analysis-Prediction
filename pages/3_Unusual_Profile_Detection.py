
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Unusual Profile Detection",
    page_icon="🔍",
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


@st.cache_resource
def load_models():
    model = joblib.load('/content/isolation_forest_model.pkl')
    scaler = joblib.load('/content/anomaly_scaler.pkl')
    return model, scaler

model, scaler = load_models()

st.title("🔍 Unusual Financial Profile Detection")

st.write(
    "Analyze financial details and identify unusual financial "
    "profiles using the Isolation Forest algorithm."
)

st.divider()

st.subheader("Enter Financial Details")

with st.form("profile_form"):

    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("Age", 18, 100, 25)
        income = st.number_input(
            "Monthly Income ($)", min_value=0.0, value=4000.0
        )
        expenses = st.number_input(
            "Monthly Expenses ($)", min_value=0.0, value=2500.0
        )
        savings = st.number_input(
            "Savings ($)", min_value=0.0, value=15000.0
        )

    with col2:
        emi = st.number_input(
            "Monthly EMI ($)", min_value=0.0, value=300.0
        )
        credit_score = st.number_input(
            "Credit Score", min_value=300, max_value=850, value=720
        )

    submitted = st.form_submit_button(
        "Analyze Financial Profile",
        use_container_width=True
    )

if submitted:

    # Calculate debt-to-income ratio
    debt_to_income_ratio = emi / income if income > 0 else 0

    # Prepare features in the exact training order
    profile = pd.DataFrame([{
        'age': age,
        'monthly_income_usd': income,
        'monthly_expenses_usd': expenses,
        'savings_usd': savings,
        'monthly_emi_usd': emi,
        'credit_score': credit_score,
        'debt_to_income_ratio': debt_to_income_ratio
    }])

    # Apply the saved scaler
    scaled_profile = scaler.transform(profile)

    # Predict unusual profile
    prediction = model.predict(scaled_profile)[0]

    st.divider()
    st.subheader("Analysis Result")

    if prediction == -1:
        st.warning("Unusual financial profile detected!")
        st.write(
            "This profile differs from common financial patterns "
            "identified in the training dataset."
        )
    else:
        st.success("No unusual financial pattern detected.")
        st.write(
            "This profile is relatively similar to the patterns "
            "identified in the training dataset."
        )

    st.metric("Debt-to-Income Ratio", f"{debt_to_income_ratio:.2%}")

    st.info(
        "This result identifies statistical anomalies. It does not "
        "indicate fraud or determine creditworthiness."
    )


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

