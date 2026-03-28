# City Finance Loan Risk Predictor - Deployment Package

This folder contains only the files needed to deploy the Streamlit app. This can be pushed to a **public** GitHub repository for free Streamlit Cloud deployment without exposing your analysis notebooks, reports, or raw data.

## 📦 Contents

```
deployment/
├── app.py                          # Streamlit application
├── requirements.txt                # Python dependencies
├── run_app.sh                      # Local test script
├── STREAMLIT_DEPLOYMENT.md         # Deployment instructions
├── models/
│   ├── xgboost_model.json         # Trained model (882 KB)
│   └── label_encoders.pkl         # Categorical encoders (1.3 KB)
└── reports/
    └── loans_processed.csv        # Processed data for stats only (5 MB)
```

**Total size:** ~6 MB (safe for public deployment)

## 🚀 Quick Deploy

### Option 1: Create New Public Repository

```bash
cd deployment
git init
git add .
git commit -m "Initial commit: Streamlit loan risk predictor"

# Create new repo on GitHub (public), then:
git remote add origin https://github.com/YOUR_USERNAME/city_finance_app.git
git branch -M main
git push -u origin main
```

### Option 2: Test Locally First

```bash
cd deployment
pip install -r requirements.txt
streamlit run app.py
```

## 🌐 Deploy to Streamlit Cloud

1. Push to a **public** GitHub repository (required for free tier)
2. Go to https://share.streamlit.io/
3. Sign in with GitHub
4. Click "New app"
5. Configure:
   - Repository: `YOUR_USERNAME/city_finance_app`
   - Branch: `main`
   - Main file path: `app.py`
6. Deploy!

## 🔒 What's NOT in This Folder (Private)

The main `city_finance` repository contains:
- ❌ Raw loan data (`loans.xlsx`)
- ❌ Analysis notebooks (EDA, clustering, modeling)
- ❌ Final reports and Word documents
- ❌ Assessment brief
- ❌ 54 analysis figures

These remain **private** in your main repository.

## ✅ What IS in This Folder (Safe for Public)

- ✅ Demo app code
- ✅ Pre-trained model (no training data exposed)
- ✅ Aggregated statistics only (no individual loan records used for predictions)

**Note:** The `loans_processed.csv` file is used ONLY for showing portfolio statistics in the app (averages, distributions). Individual customer data is never displayed or used in the public-facing interface.

## 📝 Before Deploying

1. Test locally: `streamlit run app.py`
2. Verify all 3 Quick Examples work
3. Check that predictions are reasonable
4. Ensure model files load correctly

## 🛠️ Update After Changes

If you update the model or app in the main repository:

```bash
# From main project directory
cp app.py deployment/
cp models/xgboost_model.json deployment/models/
cp models/label_encoders.pkl deployment/models/

# Push updates
cd deployment
git add .
git commit -m "Update model/app"
git push
```

Streamlit Cloud will automatically redeploy within 2-3 minutes.

---

**Ready to deploy!** 🚀
