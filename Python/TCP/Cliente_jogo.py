import socket

HOST = '127.0.0.1'
PORT = 10735

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

print("Pressione ENTER para pular")

while True:
    input()
    client.send("JUMP".encode())