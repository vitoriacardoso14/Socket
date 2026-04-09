import socket

HOST = '127.0.0.1'
PORT = 10735

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.connect((HOST, PORT))

print("Pressione ENTER para pular")

while True:
    mensagem = input() # espera o cliente apertar enter
    cliente.send("JUMP".encode()) # envia o comando para o servidor 