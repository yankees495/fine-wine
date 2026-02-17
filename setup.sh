#!/bin/bash
# Setup script for FWGS Wine Finder

echo "🍷 Setting up FWGS Wine Finder..."

# Install Python dependencies
echo "Installing dependencies..."
pip install flask requests --break-system-packages

echo ""
echo "✅ Setup complete!"
echo ""
echo "To run the app:"
echo "  python app.py"
echo ""
echo "Then open your browser to: http://localhost:5000"
echo ""
echo "⚠️  FIRST TIME SETUP:"
echo "  1. Go to the Settings tab"
echo "  2. Click 'Refresh Wine Database'"
echo "  3. Wait 2-3 minutes for wines to load"
echo "  4. Start searching!"
