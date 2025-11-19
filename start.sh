#!/bin/bash

# ===================================
# Startup Script for Unix/Linux/Mac
# ===================================

echo "🔍 Fake Review Detection API - Startup Script"
echo "=============================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt --quiet

# Download NLTK data
echo "📚 Downloading NLTK data..."
python -c "import nltk; nltk.download('brown', quiet=True); nltk.download('punkt', quiet=True)"

# Check if model exists
if [ ! -f "model/model.pkl" ]; then
    echo "⚠️  ML model not found!"
    read -p "Train model now? (y/n): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "🤖 Training model..."
        python scripts/train_model.py
    fi
fi

# Start server
echo ""
echo "🚀 Starting FastAPI server..."
echo "=============================================="
python start.py "$@"

