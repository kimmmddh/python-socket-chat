import socketserver


class ChatHandler(socketserver.BaseRequestHandler):
    users = {}

    def broadcast(self, message):
        disconnected_users = []

        for username, client_socket in self.users.items():
            try:
                client_socket.sendall(message.encode("utf-8"))
            except:
                disconnected_users.append(username)

        for username in disconnected_users:
            self.users.pop(username, None)

    def whisper(self, sender, receiver, message):
        if receiver not in self.users:
            self.request.sendall("[시스템] 상대방이 접속 중이 아닙니다.\n".encode("utf-8"))
            return

        receiver_socket = self.users[receiver]
        receiver_socket.sendall(
            f"[귓속말] {sender}: {message}\n".encode("utf-8")
        )

        sender_socket = self.users[sender]
        sender_socket.sendall(
            f"[나 → {receiver}] {message}\n".encode("utf-8")
        )

    def add_user(self, username):
        if username in self.users:
            self.request.sendall("[시스템] 이미 사용 중인 닉네임입니다.\n".encode("utf-8"))
            return False

        self.users[username] = self.request
        self.broadcast(f"[시스템] {username}님이 입장했습니다.\n")
        return True

    def remove_user(self, username):
        if username in self.users:
            del self.users[username]
            self.broadcast(f"[시스템] {username}님이 퇴장했습니다.\n")

    def handle(self):
        username = None

        try:
            while True:
                self.request.sendall("닉네임을 입력하세요: ".encode("utf-8"))
                username = self.request.recv(1024).decode("utf-8").strip()

                if username and self.add_user(username):
                    break

            while True:
                data = self.request.recv(1024)

                if not data:
                    break

                message = data.decode("utf-8").strip()

                if message == "end":
                    break

                if message.startswith("/w "):
                    parts = message.split(" ", 2)

                    if len(parts) < 3:
                        self.request.sendall(
                            "[시스템] 귓속말 형식: /w 닉네임 메시지\n".encode("utf-8")
                        )
                    else:
                        receiver = parts[1]
                        whisper_message = parts[2]
                        self.whisper(username, receiver, whisper_message)
                else:
                    self.broadcast(f"[{username}] {message}\n")

        except ConnectionResetError:
            print("클라이언트 연결이 종료되었습니다.")

        finally:
            if username:
                self.remove_user(username)


class ThreadedChatServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True


if __name__ == "__main__":
    HOST = "127.0.0.1"
    PORT = 9999

    print(f"채팅 서버 실행 중: {HOST}:{PORT}")

    with ThreadedChatServer((HOST, PORT), ChatHandler) as server:
        server.serve_forever()