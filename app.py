"""
City Finance - Loan Risk Prediction App
Interactive demo for CEO to test XGBoost model predictions
"""

import streamlit as st
import pandas as pd
import numpy as np
import xgboost as xgb
import joblib
from pathlib import Path
import plotly.graph_objects as go
import plotly.express as px

# Page config
st.set_page_config(
    page_title="City Finance - Loan Risk Predictor",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .risk-score-high {
        font-size: 3rem;
        font-weight: bold;
        color: #d62728;
        text-align: center;
    }
    .risk-score-medium {
        font-size: 3rem;
        font-weight: bold;
        color: #ff7f0e;
        text-align: center;
    }
    .risk-score-low {
        font-size: 3rem;
        font-weight: bold;
        color: #2ca02c;
        text-align: center;
    }
    .recommendation {
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
        font-size: 1.1rem;
        color: #000000;
    }
    .recommendation-reject {
        background-color: #ffe6e6;
        border-left: 5px solid #d62728;
        color: #8B0000;
    }
    .recommendation-review {
        background-color: #fff4e6;
        border-left: 5px solid #ff7f0e;
        color: #8B4500;
    }
    .recommendation-approve {
        background-color: #e6ffe6;
        border-left: 5px solid #2ca02c;
        color: #006400;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Load model and encoders
@st.cache_resource
def load_model():
    try:
        model = xgb.XGBClassifier()
        model.load_model('models/xgboost_model.json')
        label_encoders = joblib.load('models/label_encoders.pkl')
        return model, label_encoders
    except Exception as e:
        st.error(f"Error loading model: {e}")
        st.stop()

model, label_encoders = load_model()

# Load processed data for statistics
@st.cache_data
def load_data():
    try:
        df = pd.read_csv('reports/loans_processed.csv')
        return df
    except Exception as e:
        st.error(f"Error loading data: {e}")
        st.stop()

df = load_data()

# Header
st.markdown('<div class="main-header">💰 City Finance Loan Risk Predictor</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">XGBoost ML Model | 79% Accuracy | Powered by Advanced Analytics</div>', unsafe_allow_html=True)

# ==============================================================================
# PREDICTION FORM
# ==============================================================================
st.markdown("## Enter Applicant Information")

# Two columns for input
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 👤 Customer Profile")

    # Existing customer
    default_existing = st.session_state.get('existing', 'No')
    existing_customer = st.selectbox(
        "Existing Customer?",
        options=["No", "Yes"],
        index=0 if default_existing == "No" else 1,
        help="Has this customer borrowed from City Finance before?"
    )
    existing_customer_num = 0 if existing_customer == "No" else 1

    # Number of prior loans
    if existing_customer == "Yes":
        default_prior = st.session_state.get('prior_loans', 3)
        num_prior_loans = st.slider(
            "Number of Previous Loans",
            min_value=1, max_value=50, value=default_prior,
            help="How many times has this customer borrowed from City Finance?"
        )
    else:
        num_prior_loans = 0
        st.info("📌 New customer (0 prior loans)")

    # Age
    default_age = st.session_state.get('age', 35)
    age = st.slider(
        "Age",
        min_value=18, max_value=80, value=default_age,
        help="Customer's age in years"
    )

    # Gender
    default_gender = st.session_state.get('gender', 'Male')
    gender_options = ["Male", "Female", "Other"]
    gender_index = gender_options.index(default_gender) if default_gender in gender_options else 0
    gender = st.selectbox(
        "Gender",
        options=gender_options,
        index=gender_index
    )

    # State
    default_state = st.session_state.get('state', 'NSW')
    state_options = ["NSW", "VIC", "QLD", "WA", "SA", "TAS", "ACT", "NT"]
    state_index = state_options.index(default_state) if default_state in state_options else 0
    state = st.selectbox(
        "State",
        options=state_options,
        index=state_index
    )

    # Credit score
    default_has_credit = st.session_state.get('has_credit_score', True)
    has_credit_score = st.checkbox("Credit Score Available?", value=default_has_credit)
    if has_credit_score:
        default_credit_score = st.session_state.get('credit_score', 600)
        credit_score = st.slider(
            "Credit Score",
            min_value=300, max_value=850, value=default_credit_score,
            help="Higher is better (300-850 range)"
        )
        credit_score_missing = 0
    else:
        credit_score = df['Credit Score'].median()  # Use median for missing
        credit_score_missing = 1
        st.info("📌 Credit score will be imputed")

with col2:
    st.markdown("### 💵 Loan Details & Income")

    # Product
    default_product = st.session_state.get('product', 'MACC')
    product_options = ["MACC", "SACC"]
    product_index = product_options.index(default_product) if default_product in product_options else 0
    product = st.selectbox(
        "Product Type",
        options=product_options,
        index=product_index,
        help="MACC = Medium Amount Credit Contract, SACC = Small Amount Credit Contract"
    )

    # Loan amount
    default_loan_amount = st.session_state.get('loan_amount', 3000)
    loan_amount = st.number_input(
        "Loan Amount (AUD)",
        min_value=500, max_value=20000, value=default_loan_amount, step=100,
        help="Total loan amount including establishment fee"
    )

    # Payment term
    default_payment_term = st.session_state.get('payment_term', 26)
    payment_term = st.slider(
        "Payment Term (weeks)",
        min_value=4, max_value=104, value=default_payment_term,
        help="Number of weeks to repay the loan"
    )

    # Payment frequency
    default_payment_freq = st.session_state.get('payment_freq', 'Bi-weekly')
    payment_freq_options = ["Bi-weekly", "Weekly", "Monthly"]
    payment_freq_index = payment_freq_options.index(default_payment_freq) if default_payment_freq in payment_freq_options else 0
    payment_frequency = st.selectbox(
        "Payment Frequency",
        options=payment_freq_options,
        index=payment_freq_index,
        help="How often will the customer make payments?"
    )

    st.markdown("### 💰 Income Sources (Weekly)")

    # Income from work
    default_income_work = st.session_state.get('income_work', 800)
    income_work = st.number_input(
        "Income from Work (AUD/week)",
        min_value=0, max_value=5000, value=default_income_work, step=50
    )

    # Income from government benefits
    default_income_benefits = st.session_state.get('income_benefits', 0)
    income_benefits = st.number_input(
        "Government Benefits (AUD/week)",
        min_value=0, max_value=2000, value=default_income_benefits, step=50
    )

    # Income from superannuation
    default_income_super = st.session_state.get('income_super', 0)
    income_super = st.number_input(
        "Superannuation (AUD/week)",
        min_value=0, max_value=2000, value=default_income_super, step=50
    )

    # Income from child support
    default_income_child = st.session_state.get('income_child', 0)
    income_child = st.number_input(
        "Child Support (AUD/week)",
        min_value=0, max_value=1000, value=default_income_child, step=50
    )

    # Income from other sources
    default_income_other = st.session_state.get('income_other', 0)
    income_other = st.number_input(
        "Other Income (AUD/week)",
        min_value=0, max_value=2000, value=default_income_other, step=50
    )

# Calculate derived features
total_income = income_work + income_benefits + income_super + income_child + income_other

# Avoid division by zero
if total_income > 0:
    loan_to_income = loan_amount / (total_income * 52)  # Annual income
else:
    loan_to_income = 99.0  # High value indicating very high risk

# Display summary
st.markdown("---")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Weekly Income", f"${total_income:,.0f}")
with col2:
    st.metric("Annual Income", f"${total_income * 52:,.0f}")
with col3:
    st.metric("Loan-to-Income Ratio", f"{loan_to_income:.2f}")
with col4:
    if existing_customer == "Yes":
        st.metric("Customer Type", "Existing", delta="Lower Risk")
    else:
        st.metric("Customer Type", "New", delta="Higher Risk", delta_color="inverse")

# Predict button
st.markdown("---")
predict_button = st.button("🔮 Predict Default Risk", type="primary", use_container_width=True)

if predict_button:
    # Prepare input data
    input_data = {
        'Loan Amount (Including Establisment Fee)': loan_amount,
        'Payment Term': payment_term,
        'Credit Score': credit_score,
        'Age': age,
        'Weekly Income From Work': income_work,
        'Weekly Income from Government Benefits': income_benefits,
        'Weekly Income from Superannuation': income_super,
        'Weekly Income from Child Support': income_child,
        'Weekly Income from Other Sources': income_other,
        'existing_customer_num': existing_customer_num,
        'Number of loans taken out by customer with City Finance': num_prior_loans,
        'total_income': total_income,
        'loan_to_income': loan_to_income,
        'credit_score_missing': credit_score_missing,
        'Payment Frequency': payment_frequency,
        'Product': product,
        'State': state,
        'Gender': gender,
    }

    # Create DataFrame
    input_df = pd.DataFrame([input_data])

    # Encode categorical features
    for col in ['Payment Frequency', 'Product', 'State', 'Gender']:
        le = label_encoders[col]
        # Handle unseen categories
        if input_df[col].iloc[0] in le.classes_:
            input_df[col] = le.transform(input_df[col].astype(str))
        else:
            input_df[col] = -1

    # Ensure correct column order (same as training)
    numeric_features = [
        'Loan Amount (Including Establisment Fee)',
        'Payment Term',
        'Credit Score',
        'Age',
        'Weekly Income From Work',
        'Weekly Income from Government Benefits',
        'Weekly Income from Superannuation',
        'Weekly Income from Child Support',
        'Weekly Income from Other Sources',
        'existing_customer_num',
        'Number of loans taken out by customer with City Finance',
        'total_income',
        'loan_to_income',
        'credit_score_missing',
    ]

    categorical_features = [
        'Payment Frequency',
        'Product',
        'State',
        'Gender',
    ]

    X = input_df[numeric_features + categorical_features]

    # Predict
    risk_proba = model.predict_proba(X)[0][1]  # Probability of default
    risk_pct = risk_proba * 100

    # Display results
    st.markdown("---")
    st.markdown("## 🎯 Prediction Results")

    # Risk score with color coding
    if risk_pct >= 50:
        risk_class = "HIGH RISK"
        risk_color = "risk-score-high"
        recommendation = "REJECT"
        rec_class = "recommendation-reject"
        rec_icon = "🚫"
        rec_text = "This applicant shows high default risk. Recommend REJECTION or require co-signer + additional verification."
    elif risk_pct >= 35:
        risk_class = "MEDIUM RISK"
        risk_color = "risk-score-medium"
        recommendation = "MANUAL REVIEW"
        rec_class = "recommendation-review"
        rec_icon = "⚠️"
        rec_text = "This applicant shows moderate default risk. Recommend MANUAL REVIEW with additional documentation."
    else:
        risk_class = "LOW RISK"
        risk_color = "risk-score-low"
        recommendation = "APPROVE"
        rec_class = "recommendation-approve"
        rec_icon = "✅"
        rec_text = "This applicant shows low default risk. Safe to APPROVE with standard terms."

    # Display risk score
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.markdown(f'<div class="{risk_color}">{risk_pct:.1f}%</div>', unsafe_allow_html=True)
        st.markdown(f'<div style="text-align: center; font-size: 1.5rem; margin-top: -1rem;">{risk_class}</div>', unsafe_allow_html=True)

    # Gauge chart
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=risk_pct,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "Default Probability", 'font': {'size': 20}},
        number={'suffix': "%", 'font': {'size': 40}},
        gauge={
            'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': "darkgray"},
            'bar': {'color': "darkgray"},
            'bgcolor': "white",
            'borderwidth': 2,
            'bordercolor': "gray",
            'steps': [
                {'range': [0, 35], 'color': '#90EE90'},
                {'range': [35, 50], 'color': '#FFD580'},
                {'range': [50, 100], 'color': '#FFB6C1'}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 83
            }
        }
    ))

    fig.update_layout(
        height=300,
        margin=dict(l=20, r=20, t=40, b=20),
        font={'family': "Arial"}
    )

    st.plotly_chart(fig, use_container_width=True)

    # Recommendation box
    st.markdown(f'<div class="recommendation {rec_class}">{rec_icon} <strong>{recommendation}</strong><br>{rec_text}</div>', unsafe_allow_html=True)

    # Context
    st.markdown("### 📊 How Does This Compare?")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Portfolio Average",
            "27.1%",
            delta=f"{risk_pct - 27.1:.1f}%",
            delta_color="inverse"
        )

    with col2:
        if existing_customer == "Yes":
            baseline = 24.2
            baseline_label = "Existing Customer Avg"
        else:
            baseline = 32.1
            baseline_label = "New Customer Avg"

        st.metric(
            baseline_label,
            f"{baseline}%",
            delta=f"{risk_pct - baseline:.1f}%",
            delta_color="inverse"
        )

    with col3:
        # Calculate percentile
        percentile = (df['bad_loan'].mean() < risk_proba).sum() / len(df) * 100
        st.metric(
            "Risk Percentile",
            f"{100 - percentile:.0f}th",
            help="Lower percentile = higher risk"
        )

    # Top risk factors for this applicant
    st.markdown("### 🔍 Top Risk Factors for This Applicant")

    # Feature importance for this prediction
    feature_importance = {
        'Existing Customer': 'Yes' if existing_customer_num == 1 else 'No',
        'Prior Loans': num_prior_loans,
        'Age': age,
        'Loan Amount': f"${loan_amount:,.0f}",
        'Payment Frequency': payment_frequency,
        'Loan-to-Income': f"{loan_to_income:.2f}",
        'Total Income': f"${total_income * 52:,.0f}/year",
    }

    # Show key factors
    if existing_customer == "No":
        st.error("❗ **NEW CUSTOMER** - Highest risk factor (32.1% avg default rate)")
    else:
        if num_prior_loans >= 10:
            st.success(f"✅ **LOYAL CUSTOMER** - {num_prior_loans} prior loans (18.7% avg default rate)")
        elif num_prior_loans >= 3:
            st.info(f"✅ **REPEAT CUSTOMER** - {num_prior_loans} prior loans (22-24% avg default rate)")
        else:
            st.warning(f"⚠️ **LIMITED HISTORY** - Only {num_prior_loans} prior loan(s)")

    if age < 25:
        st.error(f"❗ **YOUNG APPLICANT** - Age {age} (31.2% avg default rate for under 25)")
    elif age < 35:
        st.warning(f"⚠️ **YOUNGER APPLICANT** - Age {age} (28.9% avg default rate for 25-34)")
    else:
        st.success(f"✅ **MATURE APPLICANT** - Age {age} (lower risk)")

    if loan_to_income > 0.5:
        st.error(f"❗ **HIGH DEBT BURDEN** - Loan is {loan_to_income:.1f}x annual income")
    elif loan_to_income > 0.3:
        st.warning(f"⚠️ **MODERATE DEBT BURDEN** - Loan is {loan_to_income:.1f}x annual income")
    else:
        st.success(f"✅ **MANAGEABLE DEBT** - Loan is {loan_to_income:.1f}x annual income")

    if payment_frequency == "Weekly":
        st.warning("⚠️ **WEEKLY PAYMENTS** - 9% higher default rate than bi-weekly")
    elif payment_frequency == "Bi-weekly":
        st.success("✅ **BI-WEEKLY PAYMENTS** - Lowest risk payment frequency")

# ==============================================================================
# SIDEBAR: QUICK EXAMPLES
# ==============================================================================

with st.sidebar:
    st.markdown("## 🎯 Quick Examples")

    st.markdown("Click to load pre-filled examples:")

    if st.button("✅ Low Risk Example", use_container_width=True):
        st.session_state.update({
            'existing': 'Yes',
            'prior_loans': 12,
            'age': 45,
            'gender': 'Male',
            'state': 'NSW',
            'has_credit_score': True,
            'credit_score': 650,
            'product': 'MACC',
            'loan_amount': 3000,
            'payment_term': 26,
            'payment_freq': 'Bi-weekly',
            'income_work': 1200,
            'income_benefits': 0,
            'income_super': 0,
            'income_child': 0,
            'income_other': 0
        })
        st.rerun()

    if st.button("⚠️ Medium Risk Example", use_container_width=True):
        st.session_state.update({
            'existing': 'Yes',
            'prior_loans': 2,
            'age': 32,
            'gender': 'Female',
            'state': 'VIC',
            'has_credit_score': True,
            'credit_score': 580,
            'product': 'MACC',
            'loan_amount': 4000,
            'payment_term': 39,
            'payment_freq': 'Bi-weekly',
            'income_work': 800,
            'income_benefits': 0,
            'income_super': 0,
            'income_child': 0,
            'income_other': 0
        })
        st.rerun()

    if st.button("🚫 High Risk Example", use_container_width=True):
        st.session_state.update({
            'existing': 'No',
            'prior_loans': 0,
            'age': 22,
            'gender': 'Male',
            'state': 'WA',
            'has_credit_score': True,
            'credit_score': 500,
            'product': 'SACC',
            'loan_amount': 5000,
            'payment_term': 52,
            'payment_freq': 'Weekly',
            'income_work': 200,
            'income_benefits': 300,
            'income_super': 0,
            'income_child': 0,
            'income_other': 0
        })
        st.rerun()

    st.markdown("---")
    st.markdown("## 📊 Model Stats")
    st.metric("Total Loans Analyzed", "23,411")
    st.metric("Model Accuracy (AUC)", "79%")
    st.metric("Features Used", "18")
    st.metric("Training Date", "Mar 2026")

