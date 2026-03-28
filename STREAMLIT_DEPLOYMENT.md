# Streamlit App Deployment Guide

## 🎯 Overview

Interactive loan risk prediction app for City Finance CEO to test the XGBoost model.

**Live Demo:** [Your Streamlit URL will appear here after deployment]

---

## 🚀 Quick Start (Local Testing)

### 1. Install Streamlit Dependencies

```bash
# Activate virtual environment
source venv/bin/activate

# Install Streamlit and dependencies
pip install streamlit plotly
```

### 2. Run the App Locally

```bash
streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`

---

## ☁️ Deploy to Streamlit Cloud (FREE)

### Step 1: Push to GitHub

```bash
# Add Streamlit files
git add app.py requirements_streamlit.txt STREAMLIT_DEPLOYMENT.md

# Commit
git commit -m "Add Streamlit app for interactive demo"

# Push to GitHub
git push origin main
```

### Step 2: Deploy on Streamlit Cloud

1. **Go to:** https://share.streamlit.io/

2. **Sign in** with GitHub

3. **Click "New app"**

4. **Configure:**
   - Repository: `jdbzabala/city_finance`
   - Branch: `main`
   - Main file path: `app.py`
   - Python version: 3.12

5. **Advanced settings:**
   - Requirements file: `requirements_streamlit.txt`

6. **Click "Deploy"**

7. **Wait 2-3 minutes** for deployment

8. **Copy the URL** (format: `https://[app-name].streamlit.app`)

---

## 📦 Required Files for Deployment

Make sure these files are in your repository:

- ✅ `app.py` - Streamlit application
- ✅ `requirements_streamlit.txt` - Python dependencies
- ✅ `models/xgboost_model.json` - Trained model
- ✅ `models/label_encoders.pkl` - Categorical encoders
- ✅ `reports/loans_processed.csv` - Data for statistics

---

## 🎨 App Features

### Tab 1: Predict Risk
- **Input Form:** 18 features (customer profile, loan details, income)
- **Risk Score:** 0-100% with color-coded gauge
- **Recommendation:** Approve / Review / Reject
- **Context:** Comparison to portfolio averages
- **Top Risk Factors:** Personalized for each applicant

### Tab 2: Model Performance
- **Metrics:** AUC, lift, bad loans prevented, savings
- **Threshold Analysis:** Trade-off table for different rejection rates
- **Business Impact:** Portfolio improvement and ROI

### Tab 3: About
- **Model Overview:** How it works, training details
- **Quick Examples:** 3 pre-filled scenarios (low/medium/high risk)
- **Assessment Context:** Links to full report

### Sidebar
- **Quick Examples:** One-click load scenarios
- **Model Stats:** Summary metrics
- **Resources:** Links to documentation

---

## 🧪 Test Scenarios

### Scenario 1: Low Risk (Should show ~18% risk)
- Existing Customer: **Yes**
- Prior Loans: **12**
- Age: **45**
- Income from Work: **$1,200/week**
- Loan Amount: **$3,000**
- Product: **MACC**
- Payment Frequency: **Bi-weekly**
- **Expected:** Green (Approve)

### Scenario 2: High Risk (Should show ~60% risk)
- Existing Customer: **No**
- Prior Loans: **0**
- Age: **22**
- Income from Work: **$200/week**
- Government Benefits: **$300/week**
- Loan Amount: **$5,000**
- Product: **SACC**
- Payment Frequency: **Weekly**
- **Expected:** Red (Reject)

### Scenario 3: Medium Risk (Should show ~35% risk)
- Existing Customer: **Yes**
- Prior Loans: **2**
- Age: **32**
- Income from Work: **$800/week**
- Loan Amount: **$4,000**
- Product: **MACC**
- Payment Frequency: **Bi-weekly**
- **Expected:** Orange (Manual Review)

---

## 🐛 Troubleshooting

### Issue: "Model file not found"
**Solution:** Ensure `models/xgboost_model.json` and `models/label_encoders.pkl` are in the repository

### Issue: "Data file not found"
**Solution:** Ensure `reports/loans_processed.csv` is in the repository

### Issue: App crashes on prediction
**Solution:** Check that all 18 features are being passed to the model correctly

### Issue: Streamlit Cloud deployment fails
**Solution:**
- Check `requirements_streamlit.txt` has all dependencies
- Ensure file paths are relative (not absolute)
- Check GitHub repository is public or Streamlit has access

---

## 📧 Share with Client

Once deployed, send this to Adrian (CEO):

```
Subject: City Finance Loan Risk Predictor - Interactive Demo

Hi Adrian,

I've deployed an interactive demo of the XGBoost loan risk model for you to test:

🔗 Live Demo: [YOUR STREAMLIT URL]

You can:
✅ Enter any loan application details
✅ Get instant risk predictions (0-100%)
✅ See approve/review/reject recommendations
✅ Understand which factors drive each prediction

Try these quick examples:
• Low Risk Customer (loyal, 45 years old, 12+ loans)
• High Risk Customer (new, 22 years old, first loan)
• Medium Risk Customer (2 prior loans, average profile)

The model achieves 79% accuracy and prevents $186K in bad debt at 5% rejection.

Full report and documentation: [Link to FINAL_REPORT_CEO.docx]

Let me know if you have any questions!

Best regards,
[Your Name]
```

---

## 🔒 Security Notes

- ⚠️ This demo app should NOT be used for production underwriting
- ⚠️ No sensitive customer data is stored or logged
- ⚠️ All predictions are for demonstration purposes only
- ⚠️ Real deployment would require:
  - Authentication/authorization
  - Audit logging
  - Data encryption
  - Compliance checks
  - API integration with loan management system

---

## 📊 Performance

- **Load Time:** <2 seconds
- **Prediction Time:** <100ms
- **Model Size:** 3.5 MB
- **Data Size:** 3.9 MB

---

## 🛠️ Customization

### Change Color Scheme
Edit CSS in `app.py` lines 27-75

### Add More Examples
Edit sidebar section in `app.py` lines 800-850

### Adjust Risk Thresholds
Edit threshold logic in `app.py` lines 400-420

### Add SHAP Explanations
Uncomment SHAP section (requires ~30MB additional package)

---

## ✅ Checklist Before Sharing

- [ ] Test app locally (`streamlit run app.py`)
- [ ] Test all 3 example scenarios
- [ ] Verify predictions are reasonable
- [ ] Check model files are committed to GitHub
- [ ] Deploy to Streamlit Cloud
- [ ] Test deployed URL
- [ ] Copy URL to email
- [ ] Send to client with instructions

---

**Ready to Impress! 🚀**
