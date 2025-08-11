#!/bin/bash

# Setup script for Chess Tutor application

echo "🏆 Setting up Chess Tutor..."

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed. Please install Python 3.8 or later."
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "📚 Installing dependencies..."
pip install -r requirements.txt

echo "✅ Setup complete!"
echo ""
echo "To run the chess tutor:"
echo "1. Activate the virtual environment: source venv/bin/activate"
echo "2. Set your OpenAI API key: export OPENAI_API_KEY='your-api-key'"
echo "3. Run the application: python chess_tutor.py --difficulty 1500"
echo ""
echo "For help: python chess_tutor.py --help"
