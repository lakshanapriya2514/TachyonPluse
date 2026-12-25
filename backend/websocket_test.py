import asyncio
import websockets
import json


async def test_websocket():

    uri = "ws://127.0.0.1:8000/ws"

    async with websockets.connect(uri) as websocket:

        print("WebSocket connected successfully!")

        for i in range(5):

            message = await websocket.recv()

            data = json.loads(message)

            print("Received message:", data)


if __name__ == "__main__":
    asyncio.run(test_websocket())