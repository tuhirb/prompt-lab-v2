#!/usr/bin/env bash
set -e

echo "Creating virtual environment..."
python3 -m venv venv

echo "Activating venv and installing dependencies..."
source venv/bin/activate
pip install --upgrade pip -q
pip install -r requirements.txt -q

echo ""
echo "Setup complete! To run the lab:"
echo "  source venv/bin/activate"
echo "  export ANTHROPIC_API_KEY=your_key_here"
echo "  python prompt_lab.py"
