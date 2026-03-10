import socket
import threading
from datetime import datetime

HOST = "0.0.0.0"
PORT = 5000

clients = {}
lock = threading.Lock()


def broadcast(message, sender=None):
    with lock:
        for client in list(clients.keys()):
            try:
                if client != sender:
                    client.sendall((message + "\n").encode())
            except:
                client.close()
                if client in clients:
                    del clients[client]


def save_chat(message):
    with open("chat_history.txt", "a") as f:
        f.write(message + "\n")


def log_event(event):
    with open("server_log.txt", "a") as f:
        f.write(event + "\n")


def format_message(username, msg):
    msg = msg.replace(":smile:", "😊")
    msg = msg.replace(":sad:", "😢")
    msg = msg.replace(":thumbsup:", "👍")

    time = datetime.now().strftime("%H:%M:%S")
    return f"[{time}] {username}: {msg}"


def handle_client(conn, addr):
    username = ""

    try:
        while True:
            data = conn.recv(1024).decode().strip()

            if not data:
                break

            if data.startswith("JOIN"):
                username = data.split(" ", 1)[1]

                with lock:
                    clients[conn] = username

                join_msg = f"{username} has joined the chat."
                print(join_msg)

                broadcast(join_msg, conn)
                log_event(f"{username} joined from {addr}")

            elif data.startswith("MSG"):
                msg = data.split(" ", 1)[1]

                if msg.strip() == "":
                    continue

                if len(msg) > 500:
                    conn.sendall("Message too long (max 500 chars)\n".encode())
                    continue

                message = format_message(username, msg)

                print(message)

                broadcast(message, conn)
                save_chat(message)
                log_event(message)

            elif data == "USERS":
                with lock:
                    user_list = ", ".join(clients.values())

                conn.sendall(f"Online users: {user_list}\n".encode())

            elif data.startswith("QUIT"):
                break

    except:
        pass

    finally:
        with lock:
            if conn in clients:
                del clients[conn]

        if username != "":
            leave_msg = f"{username} has left the chat."
            broadcast(leave_msg)
            log_event(f"{username} disconnected")

        conn.close()
        print(f"{addr} disconnected")


def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(10)

    print(f"Server running on port {PORT}")

    while True:
        conn, addr = server.accept()

        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()


if __name__ == "__main__":
    start_server()  