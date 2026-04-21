import asyncio
import websockets

class WebSocketServer:
    def __init__(self):
        self.clients = set()

    async def register(self, websocket):
        self.clients.add(websocket)

    async def unregister(self, websocket):
        self.clients.remove(websocket)

    async def broadcast(self, message):
        for client in self.clients:
            try:
                await client.send(message)
            except Exception as e:
                print(e)

    async def handle_client(self, websocket):
        await self.register(websocket)
        try:
            while True:
                message = await websocket.recv()
                await self.broadcast(message)
        except Exception as e:
            print(e)
        finally:
            await self.unregister(websocket)

async def main():
    server = WebSocketServer()
    async with websockets.serve(server.handle_client, "localhost", 8765):
        print("Server started on port 8765")
        await asyncio.Future()

import threading

def start_server():
    asyncio.run(main())

thread = threading.Thread(target=start_server)
thread.start()

import time
time.sleep(1)

import asyncio
import websockets

async def send_message(message):
    async with websockets.connect("ws://localhost:8765") as websocket:
        await websocket.send(message)

async def receive_messages():
    async with websockets.connect("ws://localhost:8765") as websocket:
        while True:
            message = await websocket.recv()
            print(f"Received message: {message}")

async def main():
    await asyncio.gather(send_message("Hello, world!"), receive_messages())

asyncio.run(main())