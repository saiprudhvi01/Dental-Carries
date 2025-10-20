#!/bin/bash
# Run script for Dental Caries Detection System

echo "Starting Dental Caries Detection System..."
echo "Installing requirements..."

pip install -r requirements.txt

echo "Starting Flask application..."
python app.py
