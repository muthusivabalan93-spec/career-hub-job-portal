#!/bin/bash

# Career Hub Setup Script for macOS/Linux

echo ""
echo "========================================"
echo "  Career Hub - Setup Script"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python 3 is not installed"
    echo "Please install Python from https://www.python.org/downloads/"
    exit 1
fi

echo "[✓] Python found"
python3 --version

# Create virtual environment
echo ""
echo "[*] Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "[*] Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "[*] Upgrading pip..."
python3 -m pip install --upgrade pip

# Install requirements
echo "[*] Installing dependencies..."
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "[*] Creating .env file..."
    cp .env.example .env
    echo "[!] Edit .env file and add your MongoDB connection string"
fi

echo ""
echo "========================================"
echo "  Setup Complete!"
echo "========================================"
echo ""
echo "To start the application:"
echo "  1. Run: source venv/bin/activate"
echo "  2. Run: python flask_app.py"
echo "  3. Open: http://localhost:5000"
echo ""
echo "[!] Make sure MongoDB is running!"
echo ""
