from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.services.voice_agent.conversation import generate_response
from app.services.voice_agent.tts_service import text_to_voice_bytes
import asyncio
import json

router = APIRouter()

@router.websocket("/stream")
async def voice_stream(websocket: WebSocket):
    await websocket.accept()
    conversation_history = []
    
    # Initial Greeting
    initial_greeting = "Hello! Welcome to insurance claims. Would you like to register a new claim or check status?"
    conversation_history.append({"role": "assistant", "content": initial_greeting})
    
    # Send audio for greeting
    audio_bytes = text_to_voice_bytes(initial_greeting)
    await websocket.send_bytes(audio_bytes)
    
    try:
        while True:
            # Receive data from client
            # For prototype: Expecting TEXT input first to simulate STT, 
            # or we can implement a basic STT here if needed.
            # To keep it simple as per "don't build too much", we'll assume the client sends text 
            # OR we mock STT by just echoing for now if it's bytes.
            
            # Let's handle both: Text (for testing) and Bytes (future)
            data = await websocket.receive()
            
            user_input = ""
            if "text" in data:
                user_input = data["text"]
            elif "bytes" in data:
                # TODO: Implement STT here (e.g., Whisper)
                # For now, we can't easily transcribe bytes without a model.
                # We will assume the frontend sends text for the prototype flow 
                # OR we send a message back saying "STT not implemented yet"
                await websocket.send_text("STT_NOT_IMPLEMENTED_SEND_TEXT")
                continue
            
            if not user_input:
                continue
                
            print(f"User: {user_input}")
            conversation_history.append({"role": "user", "content": user_input})
            
            # Generate LLM Response
            ai_response = generate_response(conversation_history)
            print(f"AI: {ai_response}")
            conversation_history.append({"role": "assistant", "content": ai_response})
            
            # Check for Exit
            if "EXIT:" in ai_response:
                # Send the final audio
                clean_response = ai_response.split("**EXIT:")[0].strip() # Remove the exit code for TTS
                if clean_response:
                     audio_bytes = text_to_voice_bytes(clean_response)
                     await websocket.send_bytes(audio_bytes)
                
                # Send close frame
                await websocket.close()
                break
            
            # Generate Audio
            audio_bytes = text_to_voice_bytes(ai_response)
            
            # Send Audio back
            await websocket.send_bytes(audio_bytes)
            
    except WebSocketDisconnect:
        print("Client disconnected")
