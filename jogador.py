import pygame

class Jogador():
    def __init__(self, x, y):
        self.rect= pygame.Rect(x, y, 120, 180)
        self.y = y
        self.saude = 100
        self.img_index = 0
        self.atc_index = 0
    def desenhar(self, tela, jogador, oponente, jog_dic):
        velocidade = 10

        jogador_img = jog_dic['Idle'][self.img_index]
        self.img_index += 1
        if self.img_index >= len(jog_dic['Idle']):
            self.img_index = 0

        key = pygame.key.get_pressed()
        if key[pygame.K_a] and jogador == 1 or key[pygame.K_LEFT] and jogador == 2:
            if self.img_index >= len(jog_dic['Run']):
                self.img_index = 0
            jogador_img = jog_dic['Run'][self.img_index]
            self.rect.x -= velocidade
            if self.rect.left < 0:
                self.rect.x = 0

        if key[pygame.K_d] and jogador == 1 or key[pygame.K_RIGHT] and jogador == 2:
            if self.img_index >= len(jog_dic['Run']):
                self.img_index = 0
            jogador_img = jog_dic['Run'][self.img_index]
            self.rect.x += velocidade
            if self.rect.right >= tela.get_width() :
                self.rect.x = tela.get_width() - 90

        if self.y != self.rect.y:
            self.rect.y += 6
            if self.y - self.rect.y > 25:
                if self.img_index >= len(jog_dic['Jump']):
                    self.img_index = 0
                jogador_img = jog_dic['Jump'][self.img_index]

        if((key[pygame.K_w] and jogador == 1) or (key[pygame.K_UP] and jogador == 2)) and self.rect.top > 0:
            self.img_index = 0
            jogador_img = jog_dic['Jump'][self.img_index]
            self.rect.y -= 30

        if self.atc_index != 0:
            if self.atc_index < len(jog_dic['Atack']):
                jogador_img = jog_dic['Atack'][self.atc_index]
                self.atc_index += 1
            else:
                self.atc_index = 0

        if ((key[pygame.K_SPACE] and jogador == 1) or (key[pygame.K_DOWN] and jogador == 2)) and self.atc_index == 0:
            jogador_img = jog_dic['Atack'][self.atc_index]
            self.atc_index = 1

            if self.rect.centerx < oponente.rect.centerx:
                ataque = pygame.Rect((self.rect.right, self.rect.y, 80, 180))
            else:
                ataque = pygame.Rect((self.rect.left-80, self.rect.y, 80, 180))
            if ataque.colliderect(oponente.rect) and oponente.atc_index == 0:
                oponente.saude -=10



        if self.rect.centery > oponente.rect.centerx:
            jogador_img = pygame.transform.flip(jogador_img, True, False)
        if jogador == 1:
            tela.blit(jogador_img, (self.rect.x - 300, self.rect.y - 240))
        else:
            tela.blit(jogador_img, (self.rect.x - 150, self.rect.y - 240))