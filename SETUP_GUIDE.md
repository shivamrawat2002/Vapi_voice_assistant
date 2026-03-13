# Streamlit + Vapi Voice AI Chatbot POC

## Overview

This is a **production-ready proof-of-concept** for a voice AI chatbot using:
- **Frontend**: Streamlit (simple, beautiful UI)
- **Backend**: FastAPI (REST API)
- **Voice AI**: Vapi (voice orchestration platform)

**What You Get:**
- 🎤 Real-time voice conversations
- 🧠 Multiple LLM options (GPT-4, Claude, etc.)
- 🔊 Multiple TTS voice providers
- 📊 Call analytics and transcripts
- 📝 Full conversation history

---

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                   Web Browser                            │
│  ┌──────────────────────────────────────────────────────┐
│  │  Streamlit Frontend                                  │
│  │  • Voice call interface                              │
│  │  • Chat history                                      │
│  │  • Analytics dashboard                               │
│  └──────────────┬───────────────────────────────────────┘
└─────────────────┼───────────────────────────────────────┘
                  │ HTTP REST
┌─────────────────▼───────────────────────────────────────┐
│            FastAPI Backend (Port 8000)                    │
│  ┌──────────────────────────────────────────────────────┐
│  │  • Call management                                   │
│  │  • Assistant configuration                           │
│  │  • Webhook handling                                  │
│  │  • Analytics & reporting                             │
│  └──────────────┬───────────────────────────────────────┘
└─────────────────┼───────────────────────────────────────┘
                  │ HTTPS API
┌─────────────────▼───────────────────────────────────────┐
│            Vapi Platform (api.vapi.ai)                    │
│  ┌──────────────────────────────────────────────────────┐
│  │  • Voice orchestration                               │
│  │  • STT (Deepgram, Gladia, etc.)                      │
│  │  • LLM integration (OpenAI, Anthropic, etc.)        │
│  │  • TTS (ElevenLabs, PlayHT, OpenAI, etc.)           │
│  │  • Real-time voice processing                        │
│  └──────────────────────────────────────────────────────┘
└─────────────────────────────────────────────────────────┘
```

---

## Prerequisites

- Python 3.8+
- Modern web browser
- Vapi API key (free)
- Internet connection

---

## Step 1: Get Vapi API Key (5 minutes)

1. Go to: **https://dashboard.vapi.ai**
2. Click "Sign Up" (free, no credit card required)
3. Verify email
4. Go to Settings → API Keys
5. Copy your API key
6. Save it securely

**Free Tier Includes:**
- ✅ Voice calls
- ✅ Multiple models
- ✅ Call recording
- ✅ Analytics
- ✅ Real-time transcripts

---

## Step 2: Installation

```bash
# 1. Clone or download project
cd vapi-streamlit-poc

# 2. Create virtual environment
python3 -m venv venv

# 3. Activate virtual environment
# macOS/Linux:
source venv/bin/activate

# Windows:
venv\Scripts\activate

# 4. Install dependencies
pip install -r requirements_streamlit.txt

# 5. Create .env file
cp .env.example .env

# 6. Add your Vapi API key
# Edit .env and add:
# VAPI_API_KEY=your_key_here
```

---

## Step 3: Run the Application

### Option A: Streamlit Frontend Only (Recommended)

```bash
# Activate virtual environment first
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows

# Run Streamlit app
streamlit run streamlit_app.py
```

This will:
- Open browser at: http://localhost:8501
- Show the Streamlit UI
- Make direct API calls to Vapi

### Option B: With Backend Service (Full Setup)

Terminal 1 - Start Backend:
```bash
source venv/bin/activate
python vapi_backend.py
```

Terminal 2 - Start Frontend:
```bash
source venv/bin/activate
streamlit run streamlit_app.py
```

Access at: http://localhost:8501

---

## Usage Guide

### 1. Configure Your Assistant

In the sidebar:

**Option 1: Use Existing Assistant**
- Select "Use Existing Assistant ID"
- Paste your Assistant ID from Vapi dashboard

**Option 2: Create New Assistant Inline**
- Select "Create Inline"
- Set:
  - **First Message**: What the assistant says first
  - **System Prompt**: Assistant's personality & instructions
  - **Voice Provider**: ElevenLabs, PlayHT, or OpenAI
  - **Voice ID**: Choose a specific voice
  - **LLM Model**: GPT-4, Claude, etc.
  - **Max Duration**: Call length limit

### 2. Start a Voice Call

1. Click **"🎤 Start Voice Call"** button
2. Allow microphone access (browser will ask)
3. Wait for "Call started" message
4. Speak naturally
5. Assistant responds in real-time

### 3. Monitor Analytics

- View live call metrics
- See transcript
- Check duration & cost
- Download call recording

---

## Features Explained

### 💬 Voice Call Tab
- **Start/Stop buttons** for call management
- **Real-time transcript** of conversation
- **Manual message input** for testing
- **Clear chat** button to reset

### 📊 Analytics Tab
- **Call duration** tracking
- **Message count**
- **Estimated cost**
- **Full conversation transcript**

### ⚙️ Advanced Tab
- **Tool enablement** (Calculator, Web Search, etc.)
- **Call recording** toggle
- **Interrupt settings**
- **Human transfer** option
- **Webhook configuration**

### 📚 Documentation Tab
- Quick start guide
- Feature overview
- Useful links
- Free tier limits

---

## API Reference

### Streamlit Frontend (No Manual API Calls Needed)

The Streamlit app handles all API calls. But if you need to integrate with your own system:

### FastAPI Backend Endpoints

#### Assistants
```bash
# Create assistant
POST /assistants/create
Body: {
    "first_message": "Hello!",
    "system_prompt": "You are...",
    "model": "gpt-4o-mini",
    "voice_provider": "elevenlabs",
    "voice_id": "Rachel"
}

# Get assistant
GET /assistants/{assistant_id}
```

#### Calls
```bash
# Start call
POST /calls/start
Body: {
    "assistant_id": "your_id"
    // OR
    "assistant_config": {...}
}

# End call
DELETE /calls/{call_id}

# Get call details
GET /calls/{call_id}

# List recent calls
GET /calls?limit=10
```

#### Analytics
```bash
# Get call analytics
GET /analytics/calls?hours=24

# Get webhook events
GET /analytics/webhooks?limit=50
```

#### Utilities
```bash
# Get available voices
GET /voices

# Get available models
GET /models

# Get all local calls
GET /database/calls

# Clear local database
DELETE /database/clear
```

---

## Configuration Options

### LLM Models Available

- **GPT Models**: gpt-4o-mini, gpt-4, gpt-3.5-turbo
- **Claude Models**: claude-3-5-sonnet, claude-3-opus
- **Other**: Llama, Mistral, etc. (via custom integration)

### Voice Providers

**ElevenLabs** (Premium quality)
- Rachel, Clyde, Domi, Fin, Freya, George, Grace, Harry

**PlayHT** (Natural sounding)
- Jennifer, Isaac, Marcus, James, Emilia, Bella, Luke, Amy

**OpenAI** (Built-in)
- alloy, echo, fable, onyx, nova, shimmer

### STT Providers (Auto-handled by Vapi)
- Deepgram (Default)
- Gladia
- Google Cloud Speech
- Whisper

---

## Customization Examples

### Change System Prompt

In sidebar:
```
System Prompt:
You are a customer support specialist for TechCorp.
- Be friendly and professional
- Solve issues quickly
- Escalate if needed
- Keep responses under 100 words
```

### Use Different Voice

```
Voice Provider: elevenlabs
Voice ID: Rachel (female, professional)
```

### Slower Response Time (More Accurate)

```
LLM Model: gpt-4  (vs gpt-4o-mini)
This uses more powerful model, slightly slower
```

---

## Troubleshooting

### "Vapi API key not configured"
**Solution:**
```bash
# Check .env file
cat .env

# Should show:
# VAPI_API_KEY=gsk_...

# If missing, get key from: https://dashboard.vapi.ai
```

### "Microphone not working"
**Solution:**
1. Check browser permissions
   - Chrome: Settings → Privacy → Microphone → Allow
2. Try different browser
3. Check system microphone settings

### "Call doesn't start"
**Solution:**
1. Verify Vapi API key is valid
2. Check internet connection
3. Try simpler system prompt
4. Check Vapi dashboard for errors

### "No sound from assistant"
**Solution:**
1. Check speaker volume
2. Check browser volume
3. Try different voice provider
4. Refresh page and try again

### "Backend connection refused"
**Solution:**
```bash
# Make sure backend is running
python vapi_backend.py

# Check if port 8000 is available
# Streamlit can work without backend
# (direct API calls mode)
```

---

## Performance Tips

### For Faster Responses
- Use `gpt-4o-mini` model
- Use ElevenLabs for TTS
- Keep system prompts short

### For Better Quality
- Use `gpt-4` model
- Use PlayHT for TTS
- Longer, detailed system prompts

### For Cost Optimization
- Monitor call durations
- Set appropriate max duration
- Use model overrides wisely

---

## Deployment

### Deploy Frontend (Streamlit)

#### Streamlit Cloud (Easiest - Free)
1. Push code to GitHub
2. Go to: https://share.streamlit.io
3. Connect your GitHub repo
4. Add `VAPI_API_KEY` in Secrets
5. Deploy!

#### Docker
```bash
# Build
docker build -t vapi-streamlit .

# Run
docker run -p 8501:8501 \
  -e VAPI_API_KEY=your_key \
  vapi-streamlit

# Access: http://localhost:8501
```

### Deploy Backend (FastAPI)

#### Railway (Free)
1. Push to GitHub
2. Connect to Railway
3. Add environment variable: `VAPI_API_KEY`
4. Deploy!
5. Get URL: `https://your-project.railway.app`

#### Render
1. Create new service
2. Connect GitHub
3. Set start command: `uvicorn vapi_backend:app --host 0.0.0.0 --port 8000`
4. Deploy!

#### Docker
```bash
docker run -p 8000:8000 \
  -e VAPI_API_KEY=your_key \
  vapi-api-backend
```

---

## Environment Variables

```env
# Required
VAPI_API_KEY=gsk_your_key_here

# Optional
BACKEND_URL=http://localhost:8000
LOG_LEVEL=info
DEBUG=false
```

---

## File Structure

```
vapi-streamlit-poc/
├── streamlit_app.py          # Main Streamlit frontend
├── vapi_backend.py           # FastAPI backend (optional)
├── requirements_streamlit.txt # Python dependencies
├── .env.example              # Environment template
├── .env                       # Your secrets (git ignored)
├── README.md                 # This file
├── Dockerfile                # Docker configuration
└── docker-compose.yml        # Multi-container setup
```

---

## Key Components

### Streamlit App Features
- ✅ Voice call interface
- ✅ Real-time transcription
- ✅ Call analytics
- ✅ Configuration panel
- ✅ Conversation history
- ✅ Multiple tabs for different views

### FastAPI Backend Features
- ✅ RESTful API endpoints
- ✅ Vapi API integration
- ✅ Webhook handling
- ✅ Call management
- ✅ Analytics tracking
- ✅ Error handling

### Vapi Features (Handled Automatically)
- ✅ Voice input/output
- ✅ Speech recognition
- ✅ LLM integration
- ✅ Text-to-speech
- ✅ Call recording
- ✅ Real-time transcripts

---

## Free Tier Limits

| Feature | Limit |
|---------|-------|
| API Calls/Month | Very Generous |
| Concurrent Calls | Limited |
| Call Duration | Unlimited |
| Models Available | All |
| Voice Options | All |
| Call Recording | Enabled |
| Analytics | Full |

---

## Next Steps

1. ✅ Get Vapi API key
2. ✅ Install dependencies
3. ✅ Run Streamlit app
4. ✅ Try a voice call
5. 🎉 Customize for your use case!

### Build On This:
- Add customer database integration
- Implement tool calling
- Add human escalation
- Deploy to production
- Integrate with your app

---

## Resources

| Resource | Link |
|----------|------|
| Vapi Dashboard | https://dashboard.vapi.ai |
| Vapi Docs | https://docs.vapi.ai |
| Vapi GitHub | https://github.com/VapiAI |
| Streamlit Docs | https://docs.streamlit.io |
| FastAPI Docs | https://fastapi.tiangolo.com |

---

## Support

- 📖 Read the docs: https://docs.vapi.ai
- 🐛 Issues: https://github.com/VapiAI/community/issues
- 💬 Discussions: https://github.com/VapiAI/community/discussions
- 🚀 Examples: https://github.com/VapiAI

---

## License

MIT License - Use freely for commercial and personal projects!

---

**Built with ❤️ using Streamlit + Vapi**

Happy building! 🚀
