import socket

HOST = "0.0.0.0"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((HOST, PORT))
server.listen(5)

print("DNS Server started...")
print("Waiting for clients...")

while True:
    client, address = server.accept()
    print("Connected to:", address)

    try:
        domain = client.recv(1024).decode().strip()

        print("Received domain:", domain)

        try:
            results = socket.getaddrinfo(
                domain,
                None,
                socket.AF_INET,
                socket.SOCK_STREAM
            )

            ip_addresses = sorted(
                set(result[4][0] for result in results)
            )

            response = "\n".join(ip_addresses)

        except socket.gaierror:
            response = "Domain not found or DNS resolution failed"

        client.sendall(response.encode())

    except Exception as e:
        print("Error:", e)

    finally:
        client.close()