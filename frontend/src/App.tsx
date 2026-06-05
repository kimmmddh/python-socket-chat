import { useRef, useState } from "react";
import "./App.css";

function App() {
  const socketRef = useRef<WebSocket | null>(null);

  const [nickname, setNickname] = useState<string>("");
  const [message, setMessage] = useState<string>("");
  const [messages, setMessages] = useState<string[]>([]);
  const [isConnected, setIsConnected] = useState<boolean>(false);

  const connectServer = (): void => {
    if (!nickname.trim()) {
      alert("닉네임을 입력해주세요.");
      return;
    }

    const socket = new WebSocket("ws://localhost:9999");
    socketRef.current = socket;

    socket.onopen = (): void => {
      socket.send(nickname);
      setIsConnected(true);
    };

    socket.onmessage = (event: MessageEvent<string>): void => {
      setMessages((prevMessages) => [...prevMessages, event.data]);
    };

    socket.onclose = (): void => {
      setIsConnected(false);
      setMessages((prevMessages) => [
        ...prevMessages,
        "[시스템] 서버 연결이 종료되었습니다.",
      ]);
    };

    socket.onerror = (): void => {
      alert("서버 연결 중 오류가 발생했습니다.");
    };
  };

  const sendMessage = (): void => {
    if (!message.trim()) return;

    if (!socketRef.current || socketRef.current.readyState !== WebSocket.OPEN) {
      alert("서버와 연결되어 있지 않습니다.");
      return;
    }

    socketRef.current.send(message);
    setMessage("");
  };

  const disconnectServer = (): void => {
    if (socketRef.current && socketRef.current.readyState === WebSocket.OPEN) {
      socketRef.current.send("end");
      socketRef.current.close();
    }

    socketRef.current = null;
    setIsConnected(false);
  };

  const getMessageClassName = (msg: string): string => {
    if (msg.startsWith("[시스템]")) return "message systemMessage";
    if (msg.startsWith("[나 →")) return "message myMessage";
    if (msg.startsWith("[귓속말]")) return "message whisperMessage";
    return "message";
  };

  return (
    <main className="page">
      <section className="chatContainer">
        <header className="chatHeader">
          <div>
            <h1>Python WebSocket Chat</h1>
            <p>실시간 전체 채팅과 귓속말 기능을 지원합니다.</p>
          </div>

          {isConnected && (
            <span className="statusBadge">{nickname} 접속 중</span>
          )}
        </header>

        {!isConnected ? (
          <div className="loginBox">
            <input
              value={nickname}
              onChange={(event) => setNickname(event.target.value)}
              onKeyDown={(event) => {
                if (event.key === "Enter") {
                  connectServer();
                }
              }}
              placeholder="닉네임을 입력하세요"
            />
            <button type="button" onClick={connectServer}>
              입장
            </button>
          </div>
        ) : (
          <>
            <div className="guideBox">
              귓속말 사용법: <strong>/w 닉네임 메시지</strong>
            </div>

            <div className="chatBox">
              {messages.map((msg, index) => (
                <div key={`${msg}-${index}`} className={getMessageClassName(msg)}>
                  {msg}
                </div>
              ))}
            </div>

            <div className="inputBox">
              <input
                value={message}
                onChange={(event) => setMessage(event.target.value)}
                onKeyDown={(event) => {
                  if (event.key === "Enter") {
                    sendMessage();
                  }
                }}
                placeholder="메시지 입력 또는 /w user2 안녕"
              />
              <button type="button" onClick={sendMessage}>
                전송
              </button>
              <button type="button" className="leaveButton" onClick={disconnectServer}>
                나가기
              </button>
            </div>
          </>
        )}
      </section>
    </main>
  );
}

export default App;