# Python Socket Chat

Python Socket과 WebSocket을 활용해 구현한 실시간 채팅 프로젝트입니다.

처음에는 Python `socketserver`와 Tkinter를 사용하여 데스크톱 채팅 클라이언트를 구현하였고, 이후 React + TypeScript 기반 웹 클라이언트를 추가하여 브라우저에서도 채팅을 사용할 수 있도록 확장하였습니다.

## 주요 기능

* 닉네임 입력 후 채팅방 입장
* 여러 사용자 동시 접속
* 전체 채팅(Broadcast)
* 귓속말(Whisper) 기능
* 입장 및 퇴장 알림
* Tkinter 기반 데스크톱 클라이언트
* React + TypeScript 기반 웹 클라이언트

## 기술 스택

### Backend

* Python
* socket
* socketserver
* websockets
* threading

### Frontend

* React
* TypeScript
* Vite
* CSS

## 실행 화면

### 채팅 화면

![채팅 화면](assets/img.png)

## 실행 방법

### 1. Tkinter 버전 실행

서버 실행

```bash
python server/chat_server.py
```

클라이언트 실행

```bash
python client/chat_client.py
```

여러 명의 사용자를 테스트하려면 클라이언트를 여러 개 실행하면 됩니다.

### 2. React WebSocket 버전 실행

WebSocket 라이브러리 설치

```bash
pip install websockets
```

WebSocket 서버 실행

```bash
python server/websocket_server.py
```

React 클라이언트 실행

```bash
cd frontend
npm install
npm run dev
```

브라우저 접속

```text
http://localhost:5173
```

## 귓속말 사용법

채팅 입력창에 아래 형식으로 입력합니다.

```text
/w 사용자닉네임 메시지
```

예시

```text
/w user2 안녕하세요
```

보낸 사람 화면

```text
[나 → user2] 안녕하세요
```

받는 사람 화면

```text
[귓속말] user1: 안녕하세요
```
