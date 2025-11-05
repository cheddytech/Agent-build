#!/bin/bash
# Quick start script for the web interface

echo "🤖 Starting AI Agent Web Interface..."
echo ""
echo "Installing dependencies..."
pip install -r requirements.txt --quiet

echo ""
echo "Starting web server..."
echo "============================================================"
echo "🌐 Web interface will be available at:"
echo "   http://localhost:5000"
echo ""
echo "If using GitHub Codespaces, check the Ports tab"
echo "and click the globe icon to open in browser!"
echo "============================================================"
echo ""
echo "Press CTRL+C to stop the server"
echo ""

python3 web_app.py

