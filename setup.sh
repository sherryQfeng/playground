#!/bin/bash

echo "🌤️ Texas Weather Analysis MCP Server Setup"
echo "=========================================="
echo ""

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed!"
    echo "Please install Node.js 18+ from: https://nodejs.org/"
    echo ""
    echo "After installing Node.js, run this script again."
    exit 1
fi

echo "✅ Node.js found: $(node --version)"

# Check if npm is available
if ! command -v npm &> /dev/null; then
    echo "❌ npm is not available!"
    exit 1
fi

echo "✅ npm found: $(npm --version)"
echo ""

# Install dependencies
echo "📦 Installing dependencies..."

# Try standard install first
npm install

if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed successfully!"
else
    echo "⚠️  Standard install failed. Trying alternative methods..."
    
    # Clear npm cache
    echo "🧹 Clearing npm cache..."
    npm cache clean --force
    
    # Try with legacy peer deps
    echo "🔄 Trying with --legacy-peer-deps..."
    npm install --legacy-peer-deps
    
    if [ $? -eq 0 ]; then
        echo "✅ Dependencies installed with legacy peer deps!"
    else
        # Try with force flag
        echo "🔄 Trying with --force..."
        npm install --force
        
        if [ $? -eq 0 ]; then
            echo "✅ Dependencies installed with force flag!"
        else
            echo "❌ All installation methods failed."
            echo "💡 Try manually running:"
            echo "   npm cache clean --force"
            echo "   npm install --legacy-peer-deps"
            echo "   or npm install --force"
            exit 1
        fi
    fi
fi

echo ""
echo "🚀 Setup complete! You can now:"
echo ""
echo "1. Start the MCP Server:"
echo "   npm start"
echo ""
echo "2. Launch the Web Interface (in a new terminal):"
echo "   npm run web"
echo "   Then open: http://localhost:3000"
echo ""
echo "3. Try analyzing cities like:"
echo "   - Houston, Dallas, Austin, San Antonio"
echo "   - Fort Worth, El Paso, Corpus Christi"
echo ""
echo "4. 🔐 SECURITY REMINDER:"
echo "   ✅ .gitignore file created to protect your API keys"
echo "   ✅ .env files will NOT be committed to git"
echo "   ⚠️  NEVER commit API keys to version control!"
echo ""
echo "5. 🤖 For AI-powered reports:"
echo "   - Get OpenAI API key: https://platform.openai.com/api-keys"
echo "   - Copy: cp env.example .env"
echo "   - Edit .env and add your API key"
echo "   - Restart servers"
echo ""
echo "🎯 Enjoy exploring Texas weather patterns!"

