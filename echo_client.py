import socket

HOST = "127.0.0.1"
PORT = 9100

commands = ["PING", "hello world", "TIME", "WHOAMI", "STATS", "QUIT"]

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect((HOST, PORT))

    greeting = client.recv(4096).decode()
    print(greeting)

    for command in commands:
        print(f"> {command}")
        client.sendall((command + "\n").encode())

        response = client.recv(4096).decode()
        print(response)