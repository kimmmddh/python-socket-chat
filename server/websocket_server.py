import asyncio
import websockets

users = {}


async def broadcast(message):
    disconnected_users = []

    for username, websocket in users.items():
        try:
            await websocket.send(message)
        except:
            disconnected_users.append(username)

    for username in disconnected_users:
        users.pop(username, None)


async def whisper(sender, receiver, message):
    if receiver not in users:
        await users[sender].send("[시스템] 상대방이 접속 중이 아닙니다.")
        return

    await users[receiver].send(f"[귓속말] {sender}: {message}")
    await users[sender].send(f"[나 → {receiver}] {message}")


async def handler(websocket):
    username = None

    try:
        username = await websocket.recv()

        if username in users:
            await websocket.send("[시스템] 이미 사용 중인 닉네임입니다.")
            await websocket.close()
            return

        users[username] = websocket
        await broadcast(f"[시스템] {username}님이 입장했습니다.")

        async for message in websocket:
            message = message.strip()

            if message == "end":
                break

            if message.startswith("/w "):
                parts = message.split(" ", 2)

                if len(parts) < 3:
                    await websocket.send("[시스템] 귓속말 형식: /w 닉네임 메시지")
                else:
                    receiver = parts[1]
                    whisper_message = parts[2]
                    await whisper(username, receiver, whisper_message)
            else:
                await broadcast(f"[{username}] {message}")

    except websockets.exceptions.ConnectionClosed:
        pass

    finally:
        if username and username in users:
            users.pop(username, None)
            await broadcast(f"[시스템] {username}님이 퇴장했습니다.")


async def main():
    print("WebSocket 서버 실행 중: ws://localhost:9999")

    async with websockets.serve(handler, "localhost", 9999):
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())