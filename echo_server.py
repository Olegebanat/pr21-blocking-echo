import socket
import time
import datetime

STUDENT = "Yulian Mykhalchuk"

HOST = "127.0.0.1"
PORT = 9100


def send_message(conn, text):
    conn.sendall((text + "\n").encode())


def main():
    print(f"Student: {STUDENT}")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen()

        print(f"Server listening on {HOST}:{PORT}")

        try:
            while True:
                conn, addr = server.accept()
                ip, port = addr
                started_at = time.monotonic()
                n = 0

                print(f"connected: {ip}:{port}")

                with conn:
                    greeting = f"Hello from {STUDENT}! Commands: PING | TIME | WHOAMI | STATS | QUIT"
                    send_message(conn, greeting)

                    while True:
                        data = conn.recv(4096)

                        if data == b"":
                            break

                        msg = data.decode().strip()
                        n += 1

                        print(f"<- {ip}:{port}: {msg}")

                        command = msg.upper()

                        if command == "PING":
                            reply = "PONG"
                        elif command == "TIME":
                            reply = datetime.datetime.now().isoformat(timespec="seconds")
                        elif command == "WHOAMI":
                            reply = f"{ip}:{port}"
                        elif command == "STATS":
                            uptime = int(time.monotonic() - started_at)
                            reply = f"messages: {n}, uptime: {uptime}s"
                        elif command == "QUIT":
                            reply = "BYE"
                            send_message(conn, reply)
                            print(f"-> {ip}:{port}: {reply}")
                            break
                        else:
                            reply = f"[{n}] {msg}"

                        send_message(conn, reply)
                        print(f"-> {ip}:{port}: {reply}")

                uptime = int(time.monotonic() - started_at)
                print(f"disconnected: {ip}:{port} (n={n}, uptime={uptime}s)")

        except KeyboardInterrupt:
            print("\nserver stopped")


if __name__ == "__main__":
    main()