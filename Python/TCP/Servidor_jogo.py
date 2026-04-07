import socket
import pygame

HOST = '127.0.0.1'
PORT = 10735

# SOCKET
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("Aguardando conexão...")
conn, addr = server.accept()
print("Conectado:", addr)

conn.setblocking(False)

# PYGAME
pygame.init()
tela = pygame.display.set_mode((600, 300))
pygame.display.set_caption("Dino Socket 🦖")
clock = pygame.time.Clock()
fonte = pygame.font.SysFont(None, 40)

# FUNÇÃO PARA RESETAR JOGO
def resetar_jogo():
    return 50, 200, 0, False, 600

# personagem + obstáculo
x, y, vel_y, pulando, obs_x = resetar_jogo()
gravidade = 1

estado = "JOGANDO"

rodando = True
while rodando:
    tela.fill((255,255,255))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False

        # 👇 clique do mouse no botão
        if estado == "GAME_OVER" and event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()

            # área do botão
            if 200 <= mx <= 400 and 150 <= my <= 200:
                x, y, vel_y, pulando, obs_x = resetar_jogo()
                estado = "JOGANDO"

    # ======================
    # JOGO NORMAL
    # ======================
    if estado == "JOGANDO":

        # RECEBE COMANDO
        try:
            comando = conn.recv(1024)
            if comando:
                comando = comando.decode().strip()
                if comando == "JUMP" and not pulando:
                    vel_y = -15
                    pulando = True
        except:
            pass

        # física
        vel_y += gravidade
        y += vel_y

        if y >= 200:
            y = 200
            vel_y = 0
            pulando = False

        # obstáculo
        obs_x -= 5
        if obs_x < -20:
            obs_x = 600

        # desenho
        pygame.draw.rect(tela, (0,0,0), (x, y, 40, 40))
        pygame.draw.rect(tela, (255,0,0), (obs_x, 200, 20, 40))

        # colisão
        if x < obs_x < x + 40 and y > 160:
            estado = "GAME_OVER"

    # ======================
    # TELA GAME OVER
    # ======================
    elif estado == "GAME_OVER":

        texto = fonte.render("GAME OVER", True, (0,0,0))
        tela.blit(texto, (220, 80))

        # botão
        pygame.draw.rect(tela, (0,200,0), (200, 150, 200, 50))
        botao_txt = fonte.render("Tentar novamente", True, (255,255,255))
        tela.blit(botao_txt, (210, 160))

    pygame.display.update()
    clock.tick(30)

conn.close()
server.close()
pygame.quit()