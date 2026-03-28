#!/bin/bash
# Initialize git repository for Streamlit deployment

echo "🚀 Initializing Git Repository for Streamlit Deployment"
echo "=================================================="
echo ""

# Check if already a git repo
if [ -d .git ]; then
    echo "⚠️  Git repository already exists!"
    echo "Run 'git status' to see current state"
    exit 1
fi

# Initialize git
git init
echo "✅ Initialized empty Git repository"
echo ""

# Stage all files
git add .
echo "✅ Staged all files"
echo ""

# Show what will be committed
echo "📦 Files to be committed:"
git status --short
echo ""

# Create initial commit
git commit -m "Initial commit: City Finance loan risk predictor Streamlit app

- XGBoost model for loan default prediction
- Interactive Streamlit interface
- 3 pre-configured risk scenarios
- Model achieves 79% AUC, 2.35x lift at 5% rejection rate

Ready for Streamlit Cloud deployment."

echo ""
echo "✅ Created initial commit"
echo ""
echo "🎯 Next Steps:"
echo "1. Create a new PUBLIC repository on GitHub"
echo "   Go to: https://github.com/new"
echo "   Name: city_finance_app (or your choice)"
echo "   Visibility: Public (required for free Streamlit Cloud)"
echo ""
echo "2. Link this repository:"
echo "   git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "3. Deploy on Streamlit Cloud:"
echo "   Go to: https://share.streamlit.io/"
echo "   Click 'New app' and select your repository"
echo ""
