import socket

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 5000

while True:
    domain = input("\nEnter domain name (or 'exit'): ")

    if domain.lower() == "exit":
        print("Client terminated.")
        break

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client.connect((SERVER_HOST, SERVER_PORT))

        client.sendall(domain.encode())

        response = client.recv(4096).decode()

        print("\nDNS Resolution Result:")
        print(response)

    except ConnectionRefusedError:
        print("Server is not running.")

    except Exception as e:
        print("Error:", e)

    finally:
        client.close()