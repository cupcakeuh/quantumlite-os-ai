import asyncio
import websockets
import json
import random
import time

async def simulate_stream():
    """
    Connects to the FuzzyQ WebSocket server and continuously streams random,
    simulated security telemetry. Receives real-time XAI decisions instantly.
    """
    uri = "ws://localhost:8000/api/v1/stream"
    
    print(f"Connecting to FuzzyQ Real-time Streaming Engine at {uri}...")
    
    try:
        async with websockets.connect(uri) as websocket:
            print("Connected! Starting stream...\n")
            
            while True:
                # 1. Generate Simulated Telemetry Event
                event_payload = {
                    "login_failures": round(random.uniform(0.1, 0.95), 2),
                    "unusual_location": round(random.uniform(0.1, 0.95), 2),
                    "payload_anomaly": round(random.uniform(0.1, 0.95), 2)
                }
                
                start_time = time.time()
                
                # 2. Send Event to Streaming Engine
                await websocket.send(json.dumps(event_payload))
                
                # 3. Receive Evaluated Intelligence + XAI Instantly
                response_str = await websocket.recv()
                response = json.loads(response_str)
                
                latency_ms = (time.time() - start_time) * 1000.0
                
                # Print real-time feed
                print(f"[{response['timestamp']}] latency: {latency_ms:.1f}ms")
                print(f"   Payload  : {event_payload}")
                print(f"   Decision : {response['decision']} (Risk: {response['final_risk']:.1f}%, Conf: {response['confidence']:.1f}%)")
                print(f"   XAI Logs : {response['explanation']}")
                print("-" * 60)
                
                # Wait 1 second before the next continuous stream simulation
                await asyncio.sleep(1)
                
    except ConnectionRefusedError:
        print("Failed to connect. Is the FastAPI server running?")
    except websockets.exceptions.ConnectionClosed:
        print("Streaming session ended.")
        
if __name__ == "__main__":
    asyncio.run(simulate_stream())
