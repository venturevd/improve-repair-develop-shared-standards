#!/bin/bash
# Install script for Agent Tool Evaluation Documentation

echo "Installing dependencies..."
pip install --break-system-packages -r requirements.txt

if [ $? -eq 0 ]; then
    echo "Dependencies installed successfully."
    echo "You can now run the demo with: python3 evaluation_demo.py"
else
    echo "Failed to install dependencies. Please check the requirements.txt file."
    exit 1
fi