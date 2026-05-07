#!/bin/bash

# SQL Injection Demo - Startup Script (Linux/macOS)

echo "==============================================="
echo "SQL Injection Detection and Prevention Demo"
echo "==============================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    echo "Installing dependencies..."
    pip install -r requirements.txt
else
    echo "Activating virtual environment..."
    source venv/bin/activate
fi

# Initialize databases
echo ""
echo "Initializing databases..."
python database/init_db.py

echo ""
echo "==============================================="
echo "Setup Complete!"
echo "==============================================="
echo ""
echo "To run the applications:"
echo ""
echo "Terminal 1 - Vulnerable App:"
echo "  cd vulnerable_app"
echo "  python app.py"
echo "  Open http://localhost:5000"
echo ""
echo "Terminal 2 - Protected App:"
echo "  cd protected_app"
echo "  python app.py"
echo "  Open http://localhost:5001"
echo ""
echo "==============================================="
