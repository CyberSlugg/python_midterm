#!/usr/bin/env python3
"""
TCP client for midterm.
Connects and sends messages to the server from the user.
"""

import socket


def start_client(host="127.0.0.1", port =5000):
    """Connect to the server and send messages."""
    # 1. Create the socket (IPv4, TCP)
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        print(f"[CLIENT] Connecting to {host}:{port} ...")
        # 2. Try to connect to the server
        client_socket.connect((host, port))
        print("[CLIENT] Connected! Type messages and press Enter.")
        print("Type 'quit' to close the connection. \n.")

        while True:
            # 3. Get user input
            message = input("[CLIENT] Enter message: ")

            # Send the message to the server
            client_socket.sendall((message + "\n").encode("utf-8"))

            # If the user wants to quit, send and then break
            if message.lower() == "quit":
                # Wait for server's goodbye message
                data = client_socket.recv(1024)
                if data:
                    print("[Client] Server says:", data.decode("utf-8").strip())
                print("[CLIENT] Closing connection.")
                break

            # 4. Recieve response from server
            data = client_socket.recv(1024)
            if not data:
                print("[CLIENT] Server closed the connection.")
                break

            print("[CLIENT] Received from server:", data.decode("utf-8").strip())

    except socket.error as e:
        print(f"[CLIENT] Socket error: {e}")
        print("[CLIENT] Could not connect to server. Is the server running?")

    finally:
        # 5. Make sure the socket is closed always.
        client_socket.close()
        print("[CLIENT] Client socket closed.")

def main():
    # You can change host/port if you want to test other cases
    start_client(host="127.0.0.1", port=5000)

if __name__ == "__main__":
    main()
    