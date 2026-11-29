### Server ###

import socket
import threading

HOST = "0.0.0.0"
PORT = 9999
BUFFER = 1024

def handle_client(conn, addr):
    print(f"[+] Connected: {addr}")
    try:
        conn.send("hello from server!".encode())
        while True:
            data = conn.recv(BUFFER)
            if not data:
                break
            print(f"[{addr}] {data.decode()}")
            conn.send(f"echo: {data.decode()}".encode())
    except ConnectionResetError:
        print(f"[-] {addr} disconnected abruptly")
    finally:
        conn.close()
        print(f"[-] Closed: {addr}")

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen(5)

server.settimeout(1.0)

print(f"[*] Listening on {HOST}:{PORT}")
print("[*] Press Ctrl+C to stop")

try:
    while True:
        try:
            conn, addr = server.accept()
        except socket.timeout:
            continue  # No connection yet, loop back and try again
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.daemon = True
        thread.start()
except KeyboardInterrupt:
    print("\n[*] Shutting down...")
finally:
    server.close()
    print("[*] Done.")

