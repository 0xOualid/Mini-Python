### Client ###

import socket

HOST = "192.168.100.4"
PORT = 9999
BUFFER = 1024

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client.connect((HOST, PORT))
    print(f"[+] Connected to {HOST}:{PORT}")
    print(client.recv(BUFFER).decode())

    while True:
        msg = input("You: ")
        if msg.lower() == "quit":
            break

        try:
            client.send(msg.encode())
            response = client.recv(BUFFER)
            if not response:
                print("[-] Server closed the connection.")
                break
            print(f"Server: {response.decode()}")

        except (ConnectionResetError, BrokenPipeError, OSError):
            print("[-] Lost connection to server. Exiting...")
            break

except ConnectionRefusedError:
    print(f"[-] Could not connect to {HOST}:{PORT} — is the server running?")

except KeyboardInterrupt:
    print("\n[*] Disconnecting...")

finally:
    client.close()
    print("[*] Connection closed.")

