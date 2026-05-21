#!/bin/bash

# Go to script folder
cd "$(dirname "$0")"

# Create venv if missing
if [ ! -d "venv" ]; then
    python3 -m venv venv
fi

# Activate venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run app
python main.py
