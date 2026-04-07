import socket

HOST = '127.0.0.1'
PORT = 10735

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

while True:
    msg = input("Cliente: ")
    client.send(msg.encode())

    if msg.upper() == "QUIT":
        break

    data = client.recv(1024).decode()
    print("Servidor:", data)

    if data.upper() == "QUIT":
        break

client.close()