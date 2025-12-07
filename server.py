#!/usr/bin/env python3
"""
TCP server for midterm.
For listening on localhost and echoing back messages from client.
"""

import socket


def start_server(host="127.0.0.1", port=5000):
    """Start a simple TCP server that accepts one client at a time."""
    # 1. Create the socket (IPv4, TCP)
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # 2. Allow quick reuse of the address if we restart the server
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    # 3. Bind the socket to an address (host, port)
    server_socket.bind((host, port))

    # 4. Start listening for incoming connections
    server_socket.listen(1)  # 1 = backlog, how many pending connections
    print(f"[SERVER] Listening on {host}:{port} ...")

    try:
        while True:
            print("[SERVER] Waiting for a new connection...")
            # 5. Accept a client connection (blocking call)
            client_socket, client_addr = server_socket.accept()
            print(f"[SERVER] Connection accepted from {client_addr}")

            try:
                # Talk to this client until they disconnect or send 'quit'
                while True:
                    data = client_socket.recv(1024)  # receive up to 1024 bytes
                    if not data:
                        # Client closed connection
                        print("[SERVER] Client disconnected (no data).")
                        break

                    message = data.decode("utf-8").strip()
                    print(f"[SERVER] Received from client: {message}")

                    if message.lower() == "quit":
                        # Tell client we are closing and then break
                        client_socket.sendall(b"Goodbye from server.\n")
                        print("[SERVER] Client requested to quit. Closing connection.")
                        break
                    else:
                        # Echo message back to client with a prefix
                        response = f"Server received: {message}\n"
                        client_socket.sendall(response.encode("utf-8"))
            except socket.error as e:
                print(f"[SERVER] Socket error while talking to client: {e}")
            finally:
                # Make sure this client's socket is closed
                client_socket.close()
                print("[SERVER] Closed client connection.\n")

    except KeyboardInterrupt:
        # Allow you to stop the server with Ctrl+C
        print("\n[SERVER] KeyboardInterrupt received. Shutting down server...")

    finally:
        # Always close the server socket
        server_socket.close()
        print("[SERVER] Server socket closed.")


def main():
    # You can change the port if you want, but 5000 is fine for localhost testing
    start_server(host="127.0.0.1", port=5000)


if __name__ == "__main__":
    main()