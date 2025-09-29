#!/bin/bash

echo "🤖 OpenAI Configuration Helper"
echo "============================="
echo ""

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "❌ .env file not found!"
    echo "Creating .env file from template..."
    if [ -f "env.example" ]; then
        cp env.example .env
        echo "✅ Created .env file from env.example"
    else
        echo "❌ env.example not found. Creating basic .env file..."
        cat > .env << EOF
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-3.5-turbo
OPENAI_MAX_TOKENS=1500
PORT=3000
EOF
        echo "✅ Created basic .env file"
    fi
    echo ""
fi

# Check current configuration
echo "📋 Current Configuration:"
echo "------------------------"

if grep -q "OPENAI_API_KEY=" .env; then
    key_value=$(grep "OPENAI_API_KEY=" .env | cut -d'=' -f2)
    if [ "$key_value" = "your_openai_api_key_here" ] || [ -z "$key_value" ]; then
        echo "❌ OPENAI_API_KEY: Not configured"
    elif [[ "$key_value" == sk-* ]]; then
        echo "✅ OPENAI_API_KEY: Configured (sk-***...)"
    else
        echo "⚠️  OPENAI_API_KEY: Set but format looks incorrect"
    fi
else
    echo "❌ OPENAI_API_KEY: Missing from .env"
fi

if grep -q "OPENAI_MODEL=" .env; then
    model=$(grep "OPENAI_MODEL=" .env | cut -d'=' -f2)
    echo "ℹ️  OPENAI_MODEL: $model"
else
    echo "ℹ️  OPENAI_MODEL: Using default (gpt-3.5-turbo)"
fi

if grep -q "OPENAI_MAX_TOKENS=" .env; then
    tokens=$(grep "OPENAI_MAX_TOKENS=" .env | cut -d'=' -f2)
    echo "ℹ️  OPENAI_MAX_TOKENS: $tokens"
else
    echo "ℹ️  OPENAI_MAX_TOKENS: Using default (1500)"
fi

echo ""

# Test connection if key is configured
key_value=$(grep "OPENAI_API_KEY=" .env | cut -d'=' -f2 2>/dev/null)
if [[ "$key_value" == sk-* ]]; then
    echo "🧪 Testing OpenAI Connection..."
    echo "------------------------------"
    
    # Start the web server briefly to test
    echo "Starting temporary server to test OpenAI..."
    timeout 10s npm run web > /tmp/server.log 2>&1 &
    SERVER_PID=$!
    
    # Wait a moment for server to start
    sleep 3
    
    # Test the OpenAI status endpoint
    if curl -s http://localhost:3000/api/openai-status > /tmp/openai-test.json 2>/dev/null; then
        if command -v python3 &> /dev/null; then
            python3 -c "
import json
try:
    with open('/tmp/openai-test.json', 'r') as f:
        data = json.load(f)
    print('✅ Connection test successful!')
    print(f'   Available: {data.get(\"available\", False)}')
    print(f'   Status: {data.get(\"message\", \"Unknown\")}')
    if data.get('model'):
        print(f'   Model: {data.get(\"model\")}')
except:
    print('⚠️  Could not parse test results')
"
        else
            echo "✅ Server responded to OpenAI status check"
            cat /tmp/openai-test.json
        fi
    else
        echo "❌ Could not connect to test server"
    fi
    
    # Clean up
    kill $SERVER_PID 2>/dev/null
    rm -f /tmp/openai-test.json /tmp/server.log
    
else
    echo "⚠️  Cannot test connection - API key not configured"
    echo ""
    echo "To configure your OpenAI API key:"
    echo "1. Get your API key from: https://platform.openai.com/api-keys"
    echo "2. Edit .env file: nano .env"
    echo "3. Replace 'your_openai_api_key_here' with your actual key"
    echo "4. Save and restart your servers"
fi

echo ""
echo "🎯 Configuration Options:"
echo "------------------------"
echo ""
echo "📝 Edit .env file:"
echo "   nano .env"
echo ""
echo "🚀 Restart servers after changes:"
echo "   npm start      (Terminal 1)"
echo "   npm run web    (Terminal 2)"
echo ""
echo "🧪 Test your setup:"
echo "   ./configure-openai.sh"
echo ""
echo "💰 Model options and approximate costs per report:"
echo "   gpt-3.5-turbo    ~$0.002  (Fast, economical)"
echo "   gpt-4            ~$0.060  (High quality, slower)"
echo "   gpt-4-turbo      ~$0.030  (Balanced)"
echo ""
echo "🔧 Token limits (controls report length):"
echo "   1000   Short reports (~600-800 words)"
echo "   1500   Medium reports (~1000-1200 words)"  
echo "   2000   Long reports (~1400-1600 words)"
