import socket
import threading
import sys

PORT = 5000


def receive_messages(sock):
    while True:
        try:
            message = sock.recv(1024).decode()
            if not message:
                break
            print(message.strip())
        except:
            break


def start_client():
    host = input("Enter server IP: ")

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client.connect((host, PORT))
    except:
        print("Unable to connect to server")
        return

    username = input("Enter username: ")
    client.sendall(f"JOIN {username}".encode())

    thread = threading.Thread(target=receive_messages, args=(client,))
    thread.daemon = True
    thread.start()

    while True:
        msg = input()

        if msg.strip() == "":
            print("Empty message not allowed")
            continue

        if len(msg) > 500:
            print("Message too long (max 500 characters)")
            continue

        if msg == "/quit":
            client.sendall("QUIT".encode())
            print("Disconnected from chat")
            break

        if msg == "/users":
            client.sendall("USERS".encode())
            continue

        client.sendall(f"MSG {msg}".encode())

    client.close()
    sys.exit()


if __name__ == "__main__":
    start_client()