#!/bin/bash

echo "🚀 FWGS Wine Finder - GitHub Setup"
echo "=================================="
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install git first."
    exit 1
fi

# Check if already a git repo
if [ -d .git ]; then
    echo "✅ Git repository already initialized"
else
    echo "📦 Initializing git repository..."
    git init
fi

# Check if files are staged
echo ""
echo "📝 Adding files to git..."
git add .

echo ""
echo "💾 Creating commit..."
git commit -m "Initial commit - FWGS Wine Finder app"

echo ""
echo "=================================="
echo "✅ Git repository ready!"
echo ""
echo "Next steps:"
echo ""
echo "1. Create a new repository on GitHub:"
echo "   https://github.com/new"
echo ""
echo "2. Name it: fwgs-wine-finder"
echo ""
echo "3. Make it PRIVATE (recommended)"
echo ""
echo "4. DON'T initialize with README"
echo ""
echo "5. Copy the repository URL (should look like):"
echo "   https://github.com/YOUR-USERNAME/fwgs-wine-finder.git"
echo ""
echo "6. Run these commands (replace YOUR-USERNAME):"
echo ""
echo "   git remote add origin https://github.com/YOUR-USERNAME/fwgs-wine-finder.git"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "7. Then follow DEPLOYMENT.md to deploy on Render!"
echo ""
