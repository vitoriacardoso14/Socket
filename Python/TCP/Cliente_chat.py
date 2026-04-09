import socket

TCP_IP = "127.0.0.1"
TCP_PORTA = 10735 
TAMANHO_BUFFER = 1024

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.connect((TCP_IP, TCP_PORTA))

print("Digite mensagens (QUIT para sair):")

while True:
    MENSAGEM = input("Você: ")

    cliente.send(MENSAGEM.encode('UTF-8'))

    if MENSAGEM.upper() == "QUIT":
        break

    data = cliente.recv(TAMANHO_BUFFER)
    print("Servidor:", data.decode())

    if data.decode().upper() == "QUIT":
        break

cliente.close()