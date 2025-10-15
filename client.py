import asyncio
import websockets
import json

async def simulate_client(order_id):
    uri = f"ws://127.0.0.1:8000/ws/orders/{order_id}" 
    async with websockets.connect(uri) as ws:
        while True:
            msg = await ws.recv()
            data = json.loads(msg)
            print(f"Client received: {data}")

asyncio.run(simulate_client("abc123"))
