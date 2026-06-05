import socket
import threading
import tkinter as tk
from tkinter import simpledialog, messagebox


HOST = "127.0.0.1"
PORT = 9999


class ChatClient:
    def __init__(self):
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        try:
            self.sock.connect((HOST, PORT))
        except ConnectionRefusedError:
            messagebox.showerror("연결 실패", "서버가 실행 중인지 확인해주세요.")
            return

        self.window = tk.Tk()
        self.window.title("Python Socket Chat")

        self.chat_list = tk.Listbox(self.window, width=60, height=20)
        self.chat_list.pack(padx=10, pady=10)

        self.message_input = tk.Entry(self.window, width=45)
        self.message_input.pack(side=tk.LEFT, padx=10, pady=10)
        self.message_input.bind("<Return>", self.send_message)

        self.send_button = tk.Button(self.window, text="전송", command=self.send_message)
        self.send_button.pack(side=tk.RIGHT, padx=10, pady=10)

        self.window.protocol("WM_DELETE_WINDOW", self.close)

        self.nickname = simpledialog.askstring("닉네임", "닉네임을 입력하세요.")

        if not self.nickname:
            self.nickname = "익명"

        self.sock.sendall(self.nickname.encode("utf-8"))

        receive_thread = threading.Thread(target=self.receive_message)
        receive_thread.daemon = True
        receive_thread.start()

        self.window.mainloop()

    def send_message(self, event=None):
        message = self.message_input.get().strip()

        if not message:
            return

        self.sock.sendall(message.encode("utf-8"))
        self.message_input.delete(0, tk.END)

        if message == "end":
            self.close()

    def receive_message(self):
        while True:
            try:
                message = self.sock.recv(1024).decode("utf-8")

                if not message:
                    break

                self.chat_list.insert(tk.END, message)

            except:
                break

    def close(self):
        try:
            self.sock.sendall("end".encode("utf-8"))
            self.sock.close()
        except:
            pass

        self.window.destroy()


if __name__ == "__main__":
    ChatClient()