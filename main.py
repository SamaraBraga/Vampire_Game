import pygame

from jogador import Jogador

pygame.init()

largura = 1000
altura = 600

tela=pygame.display.set_mode((largura,altura))
clock = pygame.time.Clock()
FPS = 40

fundo = pygame.image.load("./img/Battleground1.png")
fonte = pygame.font.SysFont("Arial", 40)


Countess_Lista=[
    pygame.image.load("./img/Countess_Vampire/Idle.png"),
    pygame.image.load("./img/Countess_Vampire/Jump.png"),
    pygame.image.load("./img/Countess_Vampire/Run.png"),
    pygame.image.load("./img/Countess_Vampire/Attack_1.png"),
    pygame.image.load("./img/Countess_Vampire/Dead.png")
]

Countess_dic={
    "Idle": [],
    "Jump": [],
    "Run": [],
    "Atack": [],
    "Dead": []
}
Converted_Lista=[
    pygame.image.load("./img/Converted_Vampire/Idle.png"),
    pygame.image.load("./img/Converted_Vampire/Jump.png"),
    pygame.image.load("./img/Converted_Vampire/Run.png"),
    pygame.image.load("./img/Converted_Vampire/Attack_1.png"),
    pygame.image.load("./img/Converted_Vampire/Dead.png")
]
Converted_dic={
    "Idle": [],
    "Jump": [],
    "Run": [],
    "Atack": [],
    "Dead": []
}

def imagem(dic, lista):
    for x, tipo in enumerate(dic):
        img_l = lista[x].get_width()
        img_a = lista[x].get_height()
        for i in range(int(img_l/img_a)):
            img = lista[x].subsurface((i*img_a, 0, img_a, img_a))
            dic[tipo].append(pygame.transform.scale(img, (img_a*4, img_a*4)))
    return dic

Countess= imagem(Countess_dic, Countess_Lista)
Converted = imagem(Converted_dic, Converted_Lista)

def desenhar_fundo():
    ajuste = pygame.transform.scale(fundo, (largura, altura))
    tela.blit(ajuste, (0,0))

def desenhar_saude(saude, x, y):
    taxa = saude / 100
    texto = fonte.render(str(saude), True, (255,0,0))
    tela.blit(texto, (x, y+30))
    pygame.draw.rect(tela, (255,255,255), (x-3, y-3, 406, 36))
    pygame.draw.rect(tela, (255, 0, 0), (x, y, 400, 30))
    pygame.draw.rect(tela, (255, 255, 0), (x, y, 400*taxa, 30))

jogador1= Jogador(200,310)
jogador2= Jogador(700,310)

jogar = True

while jogar:
    clock.tick(FPS)
    desenhar_fundo()
    desenhar_saude(jogador1.saude, 20, 20)
    desenhar_saude(jogador2.saude, 580, 20)
    jogador1.desenhar(tela, 1, jogador2, Countess)
    jogador2.desenhar(tela, 2, jogador1, Converted)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            jogar = False

    pygame.display.update()

pygame.quit()