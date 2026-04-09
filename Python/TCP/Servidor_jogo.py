import socket
import pygame

HOST = '127.0.0.1'
PORT = 10735

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM) # servidor tcp
server.bind((HOST, PORT))
server.listen(1) # só aceita 1 cliente

print("Aguardando conexão...") # espera o cliente se conectar
conn, addr = server.accept() # conexao com o cliente e endereco
print("Conectado:", addr)

pygame.init()
tela = pygame.display.set_mode((600, 300)) # cria janela do jogo
clock = pygame.time.Clock() # controla a velocidade do jogo (FPS)
pygame.display.set_caption("Jogo do Dinossauro")
fonte = pygame.font.SysFont(None, 40) # fonte para textos

conn.setblocking(False) # resolve PyGame "não respondendo"

dinossauro_img = pygame.image.load("dinossauro.png")
dinossauro_img = pygame.transform.scale(dinossauro_img, (40, 40))

cacto_img = pygame.image.load("cacto.png")
cacto_img = pygame.transform.scale(cacto_img, (20, 40))

# personagem
x = 50  # posicao do personagem
y = 200
vel_y = 0  # velocidade do pulo
pulando = False
gravidade = 1  # puxa o persongem para baixo apos o pulo

# obstáculo
obs_x = 600 # começa na direita da tela

estado = "JOGANDO" 

rodando = True
while rodando:
    tela.fill((255,255,255)) # pinta a tela

    for event in pygame.event.get(): # clique, fechar janela
        if event.type == pygame.QUIT: # se clicar no X fecha o jogo
            rodando = False

        # botão de reiniciar
        if estado == "GAME_OVER" and event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos() # pega onde o usuario clicou
            if 200 <= mx <= 400 and 150 <= my <= 200: # verifica se clicou dentro do botao
                x = 50
                y = 200
                vel_y = 0
                pulando = False
                obs_x = 600
                estado = "JOGANDO"  # se clicou certo, reseta tudo volta para o jogo

    # jogo
    if estado == "JOGANDO":

        try:
            data = conn.recv(1024) # recebe comando do cliente
            
            if data:
                comando = data.decode() # transforma de bytes para texto
                if comando == "JUMP" and not pulando:  # se recebeu "JUMP" e nao esta pulando, faz o personagem pular
                    vel_y = -15
                    pulando = True

        except:
            pass

        # simula o pulo, sobe -> desacelera -> desce
        vel_y += gravidade  
        y += vel_y

        if y >= 200:  # se chegou no chao, para o movimento
            y = 200
            vel_y = 0
            pulando = False

        # obstáculo
        obs_x -= 5 
        if obs_x < 0:   # quando sai da tela volta para o começo
            obs_x = 600

        # desenho
        tela.blit(dinossauro_img, (x, y))
        tela.blit(cacto_img, (obs_x, 200))

        # colisão
        if (x + 40 > obs_x and x < obs_x + 20 and y + 40 > 200): # verifica se bateu
            estado = "GAME_OVER"  # personagem morre

    # game over
    else:
        texto = fonte.render("GAME OVER", True, (0,0,0))  # cria o texto
        tela.blit(texto, (220, 80)) # desenha na tela

        pygame.draw.rect(tela, (0,200,0), (200, 150, 200, 50))  # desenha botao 
        botao = fonte.render("Reiniciar", True, (255,255,255)) # cria texto
        tela.blit(botao, (230, 160))

    pygame.draw.line(tela, (0,0,0), (0,240), (600,240), 2)
    pygame.display.update() # mostra tudo ne tela
    clock.tick(30) # limita para 30 fps

conn.close()  # fecha tudo corretamente
server.close()
pygame.quit()