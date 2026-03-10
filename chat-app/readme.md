# Simple Chat Application

## Overview
This project implements a multi-client chat application using TCP socket programming. A central server accepts connections from multiple clients and broadcasts messages between them in real time.

The system demonstrates concepts of client–server architecture, TCP communication, concurrency using threads, and a simple application-layer protocol.

---

## Project Structure

chat-app/
│
├── server/
│   └── server.py
│
├── client/
│   └── client.py
│
├── chat_history.txt
├── server_log.txt
└── README.md

---

## Requirements

- Python 3 installed
- Standard Python libraries (socket, threading, datetime)

No external libraries are required.

---

## How to Run the Application

### 1. Start the Server

Open a terminal and navigate to the project directory.

Run the following command:

python server/server.py

The server will start and listen for client connections on port 5000.

---

### 2. Start a Client

Open a new terminal window.

Navigate to the project directory and run:

python client/client.py

When prompted, enter the server IP address.

If the server is running on the same computer, use:

localhost

Then enter a username to join the chat.

---

### 3. Multiple Clients

To test multi-client communication, open multiple terminals and run the client program in each terminal.

All connected clients will be able to send and receive messages through the server.

---

## Chat Commands

The client supports the following commands:

/users  
Displays the list of currently connected users.

/quit  
Disconnects the client from the chat server.

Typing any other text will send it as a message to the chat.

---

## Communication Protocol

The client and server communicate using simple text-based commands.

JOIN <username>  
Client joins the chat.

MSG <message>  
Client sends a message to the server.

USERS  
Requests the list of connected users.

QUIT  
Client disconnects from the chat.

---

## Additional Features

The system includes the following enhancements:

- Message timestamps
- Persistent chat history stored in a file
- Online user list command
- Server event logging

---

## Notes

- The server must be started before any clients attempt to connect.
- The server supports at least 10 simultaneous clients.
- All communication uses TCP sockets.