# Python Socket Chat

## 프로젝트 소개

Python Socket 프로그래밍을 활용하여 구현한 실시간 채팅 프로그램입니다.

서버는 여러 사용자의 동시 접속을 처리하며, 전체 채팅(Broadcast)과 특정 사용자에게만 메시지를 전송하는 귓속말(Whisper) 기능을 제공합니다.

클라이언트는 Tkinter 기반 GUI로 구현하여 사용자가 채팅을 쉽게 사용할 수 있도록 구성하였습니다.

---

## 개발 환경

### Language

* Python 3

### Library

* socket
* socketserver
* threading
* tkinter

---

## 주요 기능

### 1. 사용자 접속

* 닉네임 입력 후 채팅방 입장
* 중복 닉네임 방지

### 2. 전체 채팅

* 모든 접속자에게 메시지 전송

예시

user1:
안녕하세요

출력

[user1] 안녕하세요

### 3. 귓속말 기능

특정 사용자에게만 메시지를 전송할 수 있습니다.

사용 예시

/w user2 안녕하세요

출력

[귓속말] user1: 안녕하세요

### 4. 입장 및 퇴장 알림

사용자가 입장하거나 퇴장하면 모든 사용자에게 시스템 메시지가 전송됩니다.

예시

[시스템] user1님이 입장했습니다.
[시스템] user1님이 퇴장했습니다.

---

## 프로젝트 구조

```text
python-socket-chat
├── README.md
├── .gitignore
├── server
│   └── chat_server.py
└── client
    └── chat_client.py
```

---

## 실행 방법

### 서버 실행

```bash
python server/chat_server.py
```

### 클라이언트 실행

```bash
python client/chat_client.py
```

여러 명의 사용자를 테스트하려면 클라이언트를 여러 개 실행하면 됩니다.

---

## 학습 내용

* TCP Socket 통신
* Client / Server 구조
* 멀티스레드 기반 서버 처리
* Dictionary를 활용한 사용자 관리
* Broadcast 및 Whisper 기능 구현
* Tkinter GUI 프로그래밍

---

## 개선 예정

* 채팅 로그 저장 기능
* 파일 전송 기능
* React 기반 웹 클라이언트 구현
* WebSocket 기반 구조로 리팩토링
