"""
FastAPI Backend for Vapi Voice AI Integration
Handles all Vapi API calls and webhook endpoints
"""

from fastapi import FastAPI, HTTPException, Request, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List, Dict
import httpx
import os
import json
from datetime import datetime
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Configuration
VAPI_API_KEY = os.getenv("VAPI_API_KEY", "")
VAPI_BASE_URL = "https://api.vapi.ai"

# Initialize FastAPI app
app = FastAPI(
    title="Vapi Voice AI Backend",
    description="Backend service for Vapi voice AI integration",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data Models
class CreateAssistantRequest(BaseModel):
    """Request model for creating a new assistant"""
    first_message: str
    system_prompt: str
    model: str = "gpt-4o-mini"
    voice_provider: str = "elevenlabs"
    voice_id: str = "default"
    max_duration_minutes: int = 15

class StartCallRequest(BaseModel):
    """Request model for starting a call"""
    assistant_id: Optional[str] = None
    assistant_config: Optional[CreateAssistantRequest] = None
    phone_number_id: Optional[str] = None

class EndCallRequest(BaseModel):
    """Request model for ending a call"""
    call_id: str

class WebhookPayload(BaseModel):
    """Model for Vapi webhook events"""
    event: str
    callId: str
    assistantId: Optional[str]
    timestamp: Optional[str]
    data: Optional[Dict] = None

# In-memory storage for calls and conversations
calls_database: Dict[str, dict] = {}
webhooks_database: List[dict] = []

# Vapi API Headers
def get_headers():
    """Get headers for Vapi API requests"""
    return {
        "Authorization": f"Bearer {VAPI_API_KEY}",
        "Content-Type": "application/json"
    }

# Health Check
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "ok",
        "vapi_configured": bool(VAPI_API_KEY),
        "timestamp": datetime.now().isoformat()
    }

# Assistant Management Endpoints
@app.post("/assistants/create")
async def create_assistant(config: CreateAssistantRequest):
    """Create a new Vapi assistant"""
    try:
        logger.info(f"Creating assistant with model: {config.model}")
        
        payload = {
            "firstMessage": config.first_message,
            "model": {
                "provider": "openai",
                "model": config.model,
                "messages": [
                    {
                        "role": "system",
                        "content": config.system_prompt
                    }
                ]
            },
            "voice": {
                "provider": config.voice_provider,
                "voiceId": config.voice_id
            },
            "recordingEnabled": True,
            "maxDurationSeconds": config.max_duration_minutes * 60,
            "firstMessageMode": "assistant-speaks-first",
            "interruptionsEnabled": True,
            "backgroundCallSound": "silence"
        }
        
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{VAPI_BASE_URL}/assistants",
                json=payload,
                headers=get_headers(),
                timeout=10.0
            )
        
        if response.status_code in [200, 201]:
            data = response.json()
            logger.info(f"Assistant created: {data.get('id')}")
            return {
                "success": True,
                "assistant_id": data.get("id"),
                "data": data
            }
        else:
            logger.error(f"Failed to create assistant: {response.text}")
            return {
                "success": False,
                "error": response.text
            }
    
    except Exception as e:
        logger.error(f"Error creating assistant: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/assistants/{assistant_id}")
async def get_assistant(assistant_id: str):
    """Get assistant details"""
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{VAPI_BASE_URL}/assistants/{assistant_id}",
                headers=get_headers(),
                timeout=10.0
            )
        
        if response.status_code == 200:
            return response.json()
        else:
            raise HTTPException(
                status_code=response.status_code,
                detail="Failed to fetch assistant"
            )
    
    except Exception as e:
        logger.error(f"Error fetching assistant: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# Call Management Endpoints
@app.post("/calls/start")
async def start_call(request: StartCallRequest):
    """Start a new call"""
    try:
        logger.info("Starting new call")
        
        if request.assistant_id:
            payload = {
                "assistantId": request.assistant_id
            }
        elif request.assistant_config:
            # Create inline assistant
            config = request.assistant_config
            payload = {
                "assistant": {
                    "firstMessage": config.first_message,
                    "model": {
                        "provider": "openai",
                        "model": config.model,
                        "messages": [
                            {
                                "role": "system",
                                "content": config.system_prompt
                            }
                        ]
                    },
                    "voice": {
                        "provider": config.voice_provider,
                        "voiceId": config.voice_id
                    },
                    "recordingEnabled": True,
                    "maxDurationSeconds": config.max_duration_minutes * 60
                }
            }
        else:
            raise HTTPException(
                status_code=400,
                detail="Either assistant_id or assistant_config required"
            )
        
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{VAPI_BASE_URL}/call",
                json=payload,
                headers=get_headers(),
                timeout=10.0
            )
        
        if response.status_code == 201:
            data = response.json()
            call_id = data.get("id")
            
            # Store in database
            calls_database[call_id] = {
                "id": call_id,
                "status": "started",
                "created_at": datetime.now().isoformat(),
                "messages": []
            }
            
            logger.info(f"Call started: {call_id}")
            return {
                "success": True,
                "call_id": call_id,
                "data": data
            }
        else:
            logger.error(f"Failed to start call: {response.text}")
            return {
                "success": False,
                "error": response.text
            }
    
    except Exception as e:
        logger.error(f"Error starting call: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/calls/{call_id}")
async def end_call(call_id: str):
    """End an active call"""
    try:
        logger.info(f"Ending call: {call_id}")
        
        async with httpx.AsyncClient() as client:
            response = await client.delete(
                f"{VAPI_BASE_URL}/call/{call_id}",
                headers=get_headers(),
                timeout=10.0
            )
        
        if response.status_code in [200, 204]:
            if call_id in calls_database:
                calls_database[call_id]["status"] = "ended"
                calls_database[call_id]["ended_at"] = datetime.now().isoformat()
            
            logger.info(f"Call ended: {call_id}")
            return {"success": True, "message": "Call ended successfully"}
        else:
            logger.error(f"Failed to end call: {response.text}")
            raise HTTPException(
                status_code=response.status_code,
                detail="Failed to end call"
            )
    
    except Exception as e:
        logger.error(f"Error ending call: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/calls/{call_id}")
async def get_call_details(call_id: str):
    """Get details about a specific call"""
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{VAPI_BASE_URL}/call/{call_id}",
                headers=get_headers(),
                timeout=10.0
            )
        
        if response.status_code == 200:
            data = response.json()
            
            # Merge with local data
            if call_id in calls_database:
                data.update(calls_database[call_id])
            
            return data
        else:
            raise HTTPException(
                status_code=response.status_code,
                detail="Failed to fetch call details"
            )
    
    except Exception as e:
        logger.error(f"Error fetching call details: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/calls")
async def list_calls(limit: int = 10):
    """List recent calls"""
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{VAPI_BASE_URL}/call",
                headers=get_headers(),
                timeout=10.0
            )
        
        if response.status_code == 200:
            data = response.json()
            # Limit results
            calls = data.get("calls", [])[:limit]
            return {
                "calls": calls,
                "total": len(data.get("calls", []))
            }
        else:
            raise HTTPException(
                status_code=response.status_code,
                detail="Failed to fetch calls"
            )
    
    except Exception as e:
        logger.error(f"Error fetching calls: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# Webhook Endpoint
@app.post("/webhooks/vapi")
async def handle_vapi_webhook(payload: Request):
    """Handle incoming Vapi webhooks"""
    try:
        data = await payload.json()
        logger.info(f"Received webhook: {data.get('event')}")
        
        # Store webhook
        webhooks_database.append({
            "timestamp": datetime.now().isoformat(),
            "payload": data
        })
        
        # Process based on event type
        event = data.get("event")
        call_id = data.get("callId")
        
        if call_id in calls_database:
            if event == "call-ended":
                calls_database[call_id]["status"] = "ended"
            elif event == "transcript":
                if "messages" not in calls_database[call_id]:
                    calls_database[call_id]["messages"] = []
                calls_database[call_id]["messages"].append(data.get("data"))
        
        return {"success": True, "received": True}
    
    except Exception as e:
        logger.error(f"Error processing webhook: {e}")
        return {"success": False, "error": str(e)}

# Analytics Endpoints
@app.get("/analytics/calls")
async def get_call_analytics(hours: int = 24):
    """Get call analytics"""
    try:
        # Get calls from database
        recent_calls = [
            call for call in calls_database.values()
            if "created_at" in call
        ]
        
        return {
            "total_calls": len(recent_calls),
            "calls": recent_calls,
            "webhook_events": len(webhooks_database)
        }
    
    except Exception as e:
        logger.error(f"Error getting analytics: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/analytics/webhooks")
async def get_webhook_analytics(limit: int = 50):
    """Get webhook event analytics"""
    return {
        "total_webhooks": len(webhooks_database),
        "webhooks": webhooks_database[-limit:]
    }

# Utility Endpoints
@app.get("/voices")
async def get_available_voices():
    """Get available voices by provider"""
    return {
        "elevenlabs": [
            "Rachel", "Clyde", "Domi", "Fin", "Freya", 
            "George", "Grace", "Harry"
        ],
        "playht": [
            "Jennifer", "Isaac", "Marcus", "James", 
            "Emilia", "Bella", "Luke", "Amy"
        ],
        "openai": [
            "alloy", "echo", "fable", "onyx", "nova", "shimmer"
        ]
    }

@app.get("/models")
async def get_available_models():
    """Get available LLM models"""
    return {
        "models": [
            "gpt-4o-mini",
            "gpt-4",
            "gpt-3.5-turbo",
            "claude-3-5-sonnet",
        ]
    }

# Database Operations
@app.get("/database/calls")
async def get_all_calls():
    """Get all calls from local database"""
    return {
        "calls": calls_database,
        "total": len(calls_database)
    }

@app.delete("/database/clear")
async def clear_database():
    """Clear local database"""
    global calls_database, webhooks_database
    calls_database.clear()
    webhooks_database.clear()
    return {"success": True, "message": "Database cleared"}

# Error handling
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    """Custom HTTP exception handler"""
    logger.error(f"HTTP Exception: {exc.detail}")
    return {
        "error": exc.detail,
        "status_code": exc.status_code,
        "timestamp": datetime.now().isoformat()
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )
