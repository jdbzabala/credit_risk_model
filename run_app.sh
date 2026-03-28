#!/bin/bash

# City Finance - Streamlit App Launcher
# Run this script to launch the interactive demo

echo "=========================================="
echo "City Finance Loan Risk Predictor"
echo "=========================================="
echo ""
echo "Starting Streamlit app..."
echo ""
echo "The app will open automatically in your browser."
echo "If not, navigate to: http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""
echo "=========================================="

# Activate virtual environment
source venv/bin/activate

# Run Streamlit
streamlit run app.py
