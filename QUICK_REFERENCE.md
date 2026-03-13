# Quick Reference - Streamlit + Vapi Voice AI Chatbot

## 🚀 Get Started in 5 Minutes

### 1. Get Your Free API Key
```
Go to: https://dashboard.vapi.ai
Sign up → Get API Key → Copy it
```

### 2. Setup & Run
```bash
# Clone/download project
cd vapi-streamlit-poc

# Create environment
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# or venv\Scripts\activate  # Windows

# Install
pip install -r requirements_streamlit.txt

# Configure
cp .env.example .env
# Edit .env and add your VAPI_API_KEY

# Run
streamlit run streamlit_app.py
```

### 3. Open Browser
```
http://localhost:8501
```

---

## 📋 Sidebar Configuration

### API Setup
- Paste your Vapi API key here

### Configuration Mode
**Option 1: Use Existing Assistant**
- Paste existing Assistant ID
- Use pre-configured assistant

**Option 2: Create Inline**
- Set custom first message
- Write system prompt
- Choose voice provider & ID
- Select LLM model
- Set max duration

---

## 🎤 Using Voice Calls

### Start Call
1. Click "🎤 Start Voice Call"
2. Allow microphone (browser ask)
3. Speak naturally
4. See transcript in real-time

### End Call
1. Click "⏹️ End Call"
2. Check analytics

---

## 📊 Analytics Tab

Shows after call:
- Call duration
- Message count
- Estimated cost
- Full transcript

---

## ⚙️ Configuration Examples

### Customer Support Bot
```
First Message: "Hi! How can I help you today?"
System Prompt: "You are friendly customer support agent. Help resolve issues quickly."
Voice: Rachel (elevenlabs)
Model: gpt-4o-mini
```

### Sales Assistant
```
First Message: "Hi! Can I tell you about our products?"
System Prompt: "You are sales expert. Highlight benefits. Ask about needs."
Voice: Marcus (playht)
Model: gpt-4o-mini
```

### Technical Support
```
First Message: "Hello! What technical issue can I help with?"
System Prompt: "You are experienced tech support. Ask diagnostic questions. Be thorough."
Voice: Isaac (playht)
Model: gpt-4
```

---

## 🔧 Troubleshooting

| Issue | Solution |
|-------|----------|
| API key not found | Check .env file, get key from dashboard.vapi.ai |
| Microphone blocked | Check browser permissions, Settings → Microphone |
| No call response | Check internet, verify API key, try simpler prompt |
| Slow response | Normal - depends on model. Use gpt-4o-mini for speed |

---

## 🎯 Available Options

### LLM Models
- gpt-4o-mini (fast, free)
- gpt-4 (powerful, slower)
- gpt-3.5-turbo (balanced)
- claude-3-5-sonnet (good quality)

### Voice Providers
- **elevenlabs**: Premium quality (Rachel, Clyde, etc.)
- **playht**: Natural (Jennifer, Isaac, etc.)
- **openai**: Built-in (alloy, echo, etc.)

### Voice Modes
- assistant-speaks-first (default)
- assistant-waits-for-user
- assistant-speaks-with-model-generated

---

## 💡 Pro Tips

1. **Keep system prompts focused** - Better results
2. **Use gpt-4o-mini** - Fast and free
3. **Test with different voices** - Find your favorite
4. **Set reasonable max duration** - Avoid runaway calls
5. **Enable call recording** - Review conversations

---

## 📞 What Happens When You Call

```
1. You speak
   ↓
2. Vapi transcribes (STT)
   ↓
3. LLM generates response
   ↓
4. TTS converts to speech
   ↓
5. You hear response
```

All in real-time!

---

## 🚀 Deployment

### Free Hosting Options

**Streamlit Cloud (Easiest)**
1. Push code to GitHub
2. Go to: https://share.streamlit.io
3. Deploy with one click

**Railway**
1. Connect GitHub
2. Deploy FastAPI backend
3. Set VAPI_API_KEY env var

**Render**
1. Create web service
2. Connect GitHub
3. Easy deployment

---

## 📚 Resources

- Vapi Dashboard: https://dashboard.vapi.ai
- Vapi Docs: https://docs.vapi.ai
- Streamlit Docs: https://docs.streamlit.io
- FastAPI Docs: https://fastapi.tiangolo.com
- GitHub: https://github.com/VapiAI

---

## 🆘 Common Issues

### "Module not found"
```bash
pip install -r requirements_streamlit.txt
```

### "API key invalid"
- Check VAPI_API_KEY in .env
- Get new key from dashboard.vapi.ai

### "Connection refused"
- Check internet connection
- Try different browser

---

## 💰 Pricing (Free Tier)

✅ **Completely Free:**
- API calls
- Voice conversations
- Call recording
- Transcripts
- Analytics

**No credit card required!**

---

## 🎓 Learning Path

1. ✅ Get this working
2. Learn Vapi API
3. Add custom tools
4. Deploy to production
5. Build at scale

---

## 📞 Next Steps

1. Try simple assistant first
2. Test different voices
3. Customize for your use case
4. Deploy to cloud
5. Scale up!

---

**Questions?** Check SETUP_GUIDE.md for detailed docs!
