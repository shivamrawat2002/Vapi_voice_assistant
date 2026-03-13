#!/bin/bash
# Quick Start Script for Streamlit + Vapi Voice AI Chatbot

echo ""
echo "🚀 Streamlit + Vapi Voice AI Chatbot - Quick Start"
echo "=================================================="
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3.8+"
    exit 1
fi

echo "✅ Python $(python3 --version)"
echo ""

# Create virtual environment if needed
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "✅ Activating virtual environment..."
source venv/bin/activate

# Install dependencies if needed
if ! python3 -c "import streamlit" 2>/dev/null; then
    echo ""
    echo "📦 Installing dependencies..."
    pip install --upgrade pip
    pip install -r requirements_streamlit.txt
    echo "✅ Dependencies installed"
fi

# Check .env file
if [ ! -f ".env" ]; then
    echo ""
    echo "⚠️  Creating .env file..."
    cp .env.example .env
    
    echo ""
    echo "❌ IMPORTANT: Add your Vapi API Key!"
    echo ""
    echo "Steps:"
    echo "1. Go to: https://dashboard.vapi.ai"
    echo "2. Sign up (free)"
    echo "3. Go to Settings → API Keys"
    echo "4. Copy your API key"
    echo "5. Edit .env file and add it"
    echo "6. Run this script again"
    echo ""
    
    read -p "Edit .env file now? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        ${EDITOR:-nano} .env
    fi
fi

# Check if VAPI_API_KEY is set
if ! grep -q "VAPI_API_KEY=gsk_" .env; then
    echo ""
    echo "❌ VAPI_API_KEY not found in .env"
    echo "   Get it from: https://dashboard.vapi.ai"
    exit 1
fi

echo ""
echo "=================================================="
echo "✅ All set! Starting Streamlit app..."
echo "=================================================="
echo ""
echo "🌐 Opening: http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop"
echo ""

# Run Streamlit
streamlit run streamlit_app.py --logger.level=info
