import streamlit as st
import requests
import os
from dotenv import load_dotenv

# MUST BE FIRST
st.set_page_config(page_title="Voice AI Chatbot", page_icon="🎤", layout="wide")

load_dotenv()

st.markdown("<h1 style='text-align: center;'>🎤 Voice AI Chatbot</h1><p style='text-align: center;'>Direct Vapi API (No SDK)</p>", unsafe_allow_html=True)

# Session state
if 'call_active' not in st.session_state: st.session_state.call_active = False
if 'call_id' not in st.session_state: st.session_state.call_id = None
if 'call_url' not in st.session_state: st.session_state.call_url = None
if 'public_key' not in st.session_state: st.session_state.public_key = ""
if 'assistant_id' not in st.session_state: st.session_state.assistant_id = ""

# Sidebar
with st.sidebar:
    st.header("🔧 Setup")

    st.session_state.public_key = st.text_input(
        "PUBLIC API Key",
        value=st.session_state.public_key or os.getenv('VAPI_PUBLIC_KEY', ''),
        type="password"
    )

    st.session_state.assistant_id = st.text_input(
        "Assistant ID",
        value=st.session_state.assistant_id,
        placeholder="your-assistant-id"
    )

# Main controls
col1, col2 = st.columns([1, 1])

with col1:
    if st.button("▶️ START CALL", use_container_width=True, disabled=st.session_state.call_active):
        if not st.session_state.public_key:
            st.error("Enter API Key")
        elif not st.session_state.assistant_id:
            st.error("Enter Assistant ID")
        else:
            try:
                with st.spinner("Starting call..."):
                    # FIX 1: Use Bearer token format
                    headers = {
                        'Authorization': f'Bearer {st.session_state.public_key}',
                        'Content-Type': 'application/json'
                    }

                    payload = {
                        "assistantId": st.session_state.assistant_id
                    }

                    response = requests.post(
                        'https://api.vapi.ai/call/web',
                        headers=headers,
                        json=payload
                    )

                    if response.status_code == 201:
                        data = response.json()
                        st.session_state.call_id = data.get('id')
                        st.session_state.call_url = data.get('webCallUrl')
                        st.session_state.call_active = True
                        st.success("Call created!")
                    else:
                        st.error(f"Error {response.status_code}: {response.text}")
            except Exception as e:
                st.error(f"Failed to start call: {str(e)}")

with col2:
    if st.button("⏹️ STOP CALL", use_container_width=True, disabled=not st.session_state.call_active):
        if st.session_state.call_id:
            try:
                # FIX 2: Use Bearer token format + use the stored public key (not empty env var)
                headers = {
                    'Authorization': f'Bearer {st.session_state.public_key}'
                }
                response = requests.delete(
                    f'https://api.vapi.ai/call/{st.session_state.call_id}',
                    headers=headers
                )
                if response.status_code in (200, 204):
                    st.success("Call ended")
                else:
                    st.warning(f"Stop returned {response.status_code}: {response.text}")
            except Exception as e:
                # FIX 3: Show error instead of silently swallowing it
                st.error(f"Stop failed: {str(e)}")
            finally:
                # Always reset state so UI doesn't get stuck
                st.session_state.call_active = False
                st.session_state.call_id = None
                st.session_state.call_url = None

# Status & Link
st.divider()

if st.session_state.call_active and st.session_state.call_url:
    st.success("🎤 **LIVE CALL**")
    st.markdown(f"### [🔗 CLICK TO JOIN CALL]({st.session_state.call_url})")
    st.info("Allow microphone access, then speak naturally")
else:
    st.info("📱 Click START CALL to begin")

with st.expander("ℹ️ About"):
    st.markdown("""
    **This works without any SDK!**

    Uses Vapi REST API directly:
    - `POST /call/web` — create a web call (needs **public** key with `Bearer` prefix)
    - `DELETE /call/:id` — end the call (needs **public** key with `Bearer` prefix)

    **Fixes applied vs original:**
    1. `Authorization` header now uses `Bearer <key>` format (was sending raw key)
    2. STOP CALL now uses the stored key instead of an empty env var
    3. Errors in STOP CALL are now shown instead of silently ignored
    4. UI state always resets after stopping, even if the API call fails
    """)