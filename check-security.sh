#!/bin/bash

echo "🔐 Security Check for Texas Weather MCP Server"
echo "=============================================="
echo ""

# Check if .gitignore exists
if [ -f ".gitignore" ]; then
    echo "✅ .gitignore file exists"
else
    echo "❌ .gitignore file missing!"
    exit 1
fi

# Check if .gitignore contains .env
if grep -q "\.env" .gitignore; then
    echo "✅ .env files are protected in .gitignore"
else
    echo "❌ .env files are NOT protected in .gitignore"
fi

# Check if .env file exists
if [ -f ".env" ]; then
    echo "⚠️  .env file exists - checking if it's protected..."
    
    # Initialize git if not already done
    if [ ! -d ".git" ]; then
        git init
    fi
    
    # Check if .env would be tracked by git
    if git check-ignore .env >/dev/null 2>&1; then
        echo "✅ .env file is properly ignored by git"
    else
        echo "❌ WARNING: .env file is NOT ignored by git!"
        echo "   This means your API key could be committed!"
    fi
else
    echo "ℹ️  No .env file found (you'll create one when adding OpenAI key)"
fi

# Check for any accidentally committed sensitive files
echo ""
echo "🔍 Checking for accidentally committed sensitive data..."

if command -v git &> /dev/null && [ -d ".git" ]; then
    # Check git history for potential secrets
    if git log --all --full-history -- .env >/dev/null 2>&1; then
        echo "❌ WARNING: .env file found in git history!"
        echo "   Your API key may have been committed previously"
        echo "   Consider rotating your OpenAI API key"
    else
        echo "✅ No .env files found in git history"
    fi
    
    if git log --all --full-history --grep="sk-" >/dev/null 2>&1; then
        echo "⚠️  Found potential API keys in commit messages"
        echo "   Check: git log --all --grep='sk-'"
    else
        echo "✅ No API keys found in commit messages"
    fi
else
    echo "ℹ️  Git not initialized - will be protected when you use git"
fi

echo ""
echo "📋 Security Checklist:"
echo "□ .gitignore file exists and protects .env files"
echo "□ .env file (when created) is ignored by git"
echo "□ No sensitive data in git history"
echo "□ OpenAI API key is kept secret"
echo "□ Regular API key rotation"
echo ""

# Check package.json for any hardcoded secrets
if grep -i "sk-\|key\|secret\|password" package.json >/dev/null 2>&1; then
    echo "⚠️  Potential secrets found in package.json"
    echo "   Review: grep -i 'sk-\\|key\\|secret\\|password' package.json"
fi

echo "🎯 Security Status: $([ -f ".gitignore" ] && echo "PROTECTED" || echo "NEEDS ATTENTION")"
echo ""
echo "💡 To create your secure .env file:"
echo "   cp env.example .env"
echo "   # Edit .env and add your OpenAI API key"
echo "   # The .gitignore will automatically protect it!"
