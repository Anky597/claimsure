import requests
import asyncio
import websockets
import json
import os

BASE_URL = "http://localhost:6989"
WS_URL = "ws://localhost:6989/voice/stream"

def test_health():
    print("\n--- Testing Health Check ---")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        assert response.status_code == 200
    except Exception as e:
        print(f"Health check failed: {e}")

def test_ingestion():
    print("\n--- Testing Ingestion Service ---")
    # Create dummy file
    filename = "test_image.jpg"
    with open(filename, "wb") as f:
        f.write(b"fake image content")

    try:
        # Upload
        files = {'file': (filename, open(filename, 'rb'), 'image/jpeg')}
        data = {'case_id': 'CASE-123'}
        response = requests.post(f"{BASE_URL}/ingest/upload", files=files, data=data)
        print(f"Upload Status: {response.status_code}")
        print(f"Upload Response: {response.json()}")
        assert response.status_code == 200
        
        # Webhook
        webhook_payload = {"sender": "test@example.com", "body": "Claim details..."}
        response = requests.post(f"{BASE_URL}/ingest/webhook/email", json=webhook_payload)
        print(f"Webhook Status: {response.status_code}")
        assert response.status_code == 200

    except Exception as e:
        print(f"Ingestion test failed: {e}")
    finally:
        if os.path.exists(filename):
            os.remove(filename)

def test_intelligence():
    print("\n--- Testing Intelligence Service ---")
    try:
        # Analyze
        payload = {
            "user_submission": {"description": "Hit a pole"},
            "location": "New York, NY",
            "date": "2023-12-15 14:30:00"
        }
        response = requests.post(f"{BASE_URL}/intelligence/analyze", json=payload)
        print(f"Analyze Status: {response.status_code}")
        # print(f"Analyze Response: {response.json()}") # Might be large
        assert response.status_code == 200

        # History
        response = requests.get(f"{BASE_URL}/intelligence/history/CLIENT-001")
        print(f"History Status: {response.status_code}")
        assert response.status_code == 200

    except Exception as e:
        print(f"Intelligence test failed: {e}")

def test_estimation():
    print("\n--- Testing Estimation Service ---")
    try:
        payload = {"damage_analysis": ["Front Bumper"]}
        response = requests.post(f"{BASE_URL}/estimation/calculate", json=payload)
        print(f"Estimate Status: {response.status_code}")
        print(f"Estimate Response: {response.json()}")
        assert response.status_code == 200
    except Exception as e:
        print(f"Estimation test failed: {e}")

async def test_voice_agent():
    print("\n--- Testing Voice Agent (WebSocket) ---")
    try:
        async with websockets.connect(WS_URL) as websocket:
            print("Connected to WebSocket")
            
            # Receive Greeting Audio
            greeting_audio = await websocket.recv()
            print(f"Received Greeting Audio ({len(greeting_audio)} bytes)")
            
            # Send Intent
            print("Sending: 'Register a new claim'")
            await websocket.send(json.dumps({"text": "Register a new claim"}))
            
            # Receive Response Audio
            response_audio = await websocket.recv()
            print(f"Received Response Audio ({len(response_audio)} bytes)")
            
            # Send Policy Number (just to test flow)
            print("Sending: 'POL-123456'")
            await websocket.send(json.dumps({"text": "POL-123456"}))
            
            # Receive Response Audio
            response_audio_2 = await websocket.recv()
            print(f"Received Response Audio 2 ({len(response_audio_2)} bytes)")
            
            print("Voice Agent Test Completed")

    except Exception as e:
        print(f"Voice Agent test failed: {e}")

if __name__ == "__main__":
    print("Starting Backend Tests...")
    print("Ensure server is running on port 6989")
    
    test_health()
    test_ingestion()
    test_intelligence()
    test_estimation()
    
    # Run Async Voice Test
    asyncio.run(test_voice_agent())
    
    print("\nAll Tests Finished.")
