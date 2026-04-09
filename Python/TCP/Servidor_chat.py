import socket

TCP_IP = "127.0.0.1"
TCP_PORTA = 10735 
TAMANHO_BUFFER = 1024

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.bind((TCP_IP, TCP_PORTA))
servidor.listen(1)

print("Servidor disponível na porta 10735 e escutando...")

conn, addr = servidor.accept()
print('Endereço conectado:', addr)

while True:
    data = conn.recv(TAMANHO_BUFFER)

    if not data:
        break

    mensagem = data.decode()
    print("Cliente:", mensagem)

    if mensagem.upper() == "QUIT":
        conn.send("QUIT".encode())
        break

    resposta = input("Servidor: ")
    conn.send(resposta.encode())

    if resposta.upper() == "QUIT":
        break

conn.close()
servidor.close()