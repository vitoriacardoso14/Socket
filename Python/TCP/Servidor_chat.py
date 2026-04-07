import socket

HOST = '127.0.0.1'
PORT = 10735  

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("Servidor esperando conexão...")
conn, addr = server.accept()
print("Conectado por:", addr)

while True:
    data = conn.recv(1024).decode()

    if data.upper() == "QUIT":
        print("Cliente encerrou o chat.")
        break

    print("Cliente:", data)

    msg = input("Servidor: ")
    conn.send(msg.encode())

    if msg.upper() == "QUIT":
        break

conn.close()