import math
import random
from pygame import Rect

LARGURA = 800
ALTURA = 600
TITULO = "Aventura Plataforma"

MENU = "menu"
JOGANDO = "jogando"
FIM_DE_JOGO = "fim_de_jogo"
INSTRUCOES = "instrucoes"
VITORIA = "vitoria"

estado_jogo = MENU
som_ligado = True
tempo_mensagem_moeda = 0


class SpriteAnimado:
    def __init__(self, x, y, quadros_parado, quadros_andando):
        self.x = x
        self.y = y
        self.quadros_parado = quadros_parado
        self.quadros_andando = quadros_andando
        self.quadro_atual = 0
        self.contador_animacao = 0
        self.velocidade_animacao = 10
        self.esta_andando = False
        self.olhando_direita = True

    def atualizar_animacao(self):
        self.contador_animacao += 1
        if self.contador_animacao >= self.velocidade_animacao:
            self.contador_animacao = 0
            quadros = self.quadros_andando if self.esta_andando else self.quadros_parado
            self.quadro_atual = (self.quadro_atual + 1) % len(quadros)

    def pegar_imagem_atual(self):
        quadros = self.quadros_andando if self.esta_andando else self.quadros_parado
        return quadros[self.quadro_atual]


class Jogador(SpriteAnimado):
    def __init__(self, x, y):
        super().__init__(x, y, ["heroi_parado"], ["heroi_andando1", "heroi_andando2"])
        self.largura = 32
        self.altura = 48
        self.velocidade_x = 0
        self.velocidade_y = 0
        self.velocidade = 3
        self.forca_pulo = 12
        self.gravidade = 0.6
        self.no_chao = False
        self.vidas = 3
        self.moedas = 0

    def mover(self, direcao):
        self.velocidade_x = direcao * self.velocidade
        self.esta_andando = abs(direcao) > 0
        if direcao != 0:
            self.olhando_direita = direcao > 0

    def pular(self):
        if self.no_chao:
            self.velocidade_y = -self.forca_pulo
            tocar_efeito_sonoro(600, 0.05)

    def atualizar(self, plataformas):
        self.velocidade_y += self.gravidade
        self.x += self.velocidade_x
        self.y += self.velocidade_y

        self.no_chao = False
        retangulo_jogador = Rect(self.x, self.y, self.largura, self.altura)

        for plataforma in plataformas:
            if retangulo_jogador.colliderect(plataforma):
                if self.velocidade_y > 0:
                    self.y = plataforma.top - self.altura
                    self.velocidade_y = 0
                    self.no_chao = True
                elif self.velocidade_y < 0:
                    self.y = plataforma.bottom
                    self.velocidade_y = 0

        self.x = max(0, min(LARGURA - self.largura, self.x))

        if self.y > ALTURA:
            self.vidas -= 1
            self.x = 100
            self.y = 100
            self.velocidade_y = 0

        self.atualizar_animacao()

    def pegar_retangulo(self):
        return Rect(self.x, self.y, self.largura, self.altura)


class Inimigo(SpriteAnimado):
    def __init__(self, x, y, inicio_patrulha, fim_patrulha):
        super().__init__(x, y, ["inimigo_parado"], ["inimigo_andando1", "inimigo_andando2"])
        self.largura = 32
        self.altura = 32
        self.inicio_patrulha = inicio_patrulha
        self.fim_patrulha = fim_patrulha
        self.velocidade = 1.5
        self.direcao = 1
        self.esta_andando = True

    def atualizar(self):
        self.x += self.velocidade * self.direcao

        if self.x >= self.fim_patrulha:
            self.direcao = -1
            self.olhando_direita = False
        elif self.x <= self.inicio_patrulha:
            self.direcao = 1
            self.olhando_direita = True

        self.atualizar_animacao()

    def pegar_retangulo(self):
        return Rect(self.x, self.y, self.largura, self.altura)


class Moeda:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.largura = 20
        self.altura = 20
        self.coletada = False
        self.animacao = 0

    def atualizar(self):
        self.animacao = (self.animacao + 0.1) % (2 * math.pi)

    def pegar_retangulo(self):
        return Rect(self.x, self.y, self.largura, self.altura)


class Botao:
    def __init__(self, x, y, largura, altura, texto):
        self.retangulo = Rect(x, y, largura, altura)
        self.texto = texto
        self.esta_sobre = False

    def verificar_mouse_sobre(self, posicao_mouse):
        self.esta_sobre = self.retangulo.collidepoint(posicao_mouse)

    def foi_clicado(self, posicao_mouse):
        return self.retangulo.collidepoint(posicao_mouse)


jogador = Jogador(100, 100)

plataformas = [
    Rect(0, 550, 800, 50),
    Rect(200, 450, 150, 20),
    Rect(450, 350, 150, 20),
    Rect(100, 250, 150, 20),
    Rect(600, 450, 150, 20),
]

inimigos = [
    Inimigo(220, 418, 200, 330),
    Inimigo(470, 318, 450, 580),
]

moedas = [
    Moeda(230, 400),
    Moeda(280, 400),
    Moeda(500, 300),
    Moeda(150, 200),
    Moeda(650, 400),
]

botao_iniciar = Botao(300, 180, 200, 50, "Iniciar Jogo")
botao_instrucoes = Botao(300, 250, 200, 50, "Instruções")
botao_som = Botao(300, 320, 200, 50, "Som: LIGADO")
botao_sair = Botao(300, 390, 200, 50, "Sair")
botoes_menu = [botao_iniciar, botao_instrucoes, botao_som, botao_sair]


def update():
    global estado_jogo, tempo_mensagem_moeda

    if estado_jogo == JOGANDO:
        tempo_mensagem_moeda = max(0, tempo_mensagem_moeda - 1)

        direcao = 0
        if keyboard.left:
            direcao = -1
        elif keyboard.right:
            direcao = 1
        jogador.mover(direcao)

        if keyboard.space:
            jogador.pular()

        jogador.atualizar(plataformas)

        for inimigo in inimigos:
            inimigo.atualizar()
            if jogador.pegar_retangulo().colliderect(inimigo.pegar_retangulo()):
                jogador.vidas -= 1
                jogador.x = 100
                jogador.y = 100
                tocar_efeito_sonoro(200, 0.2)

        for moeda in moedas:
            if not moeda.coletada:
                moeda.atualizar()
                if jogador.pegar_retangulo().colliderect(moeda.pegar_retangulo()):
                    moeda.coletada = True
                    jogador.moedas += 1
                    tempo_mensagem_moeda = 60
                    tocar_efeito_sonoro(800, 0.1)

                    if jogador.moedas >= len(moedas):
                        estado_jogo = VITORIA
                        tocar_efeito_sonoro(1000, 0.3)

        if jogador.vidas <= 0:
            estado_jogo = FIM_DE_JOGO


def draw():
    screen.clear()

    if estado_jogo == MENU:
        desenhar_menu()
    elif estado_jogo == JOGANDO:
        desenhar_jogo()
    elif estado_jogo == FIM_DE_JOGO:
        desenhar_game_over()
    elif estado_jogo == INSTRUCOES:
        desenhar_instrucoes()
    elif estado_jogo == VITORIA:
        desenhar_vitoria()


def desenhar_menu():
    screen.fill((50, 100, 150))
    screen.draw.text("AVENTURA PLATAFORMA", center=(LARGURA/2, 100),
                     fontsize=50, color="white")

    for botao in botoes_menu:
        cor = (100, 200, 100) if botao.esta_sobre else (70, 140, 70)
        screen.draw.filled_rect(botao.retangulo, cor)
        screen.draw.text(botao.texto, center=botao.retangulo.center,
                        fontsize=30, color="white")


def desenhar_jogo():
    screen.fill((135, 206, 235))

    for plataforma in plataformas:
        screen.draw.filled_rect(plataforma, (101, 67, 33))

    for moeda in moedas:
        if not moeda.coletada:
            movimento_vertical = math.sin(moeda.animacao) * 3
            screen.draw.filled_circle(
                (moeda.x + 10, moeda.y + 10 + movimento_vertical),
                10, (255, 215, 0)
            )

    cor_jogador = (0, 150, 255) if jogador.olhando_direita else (0, 100, 200)
    screen.draw.filled_rect(jogador.pegar_retangulo(), cor_jogador)

    for inimigo in inimigos:
        cor_inimigo = (255, 50, 50) if inimigo.olhando_direita else (200, 30, 30)
        screen.draw.filled_rect(inimigo.pegar_retangulo(), cor_inimigo)

    screen.draw.text(f"Vidas: {jogador.vidas}", topleft=(10, 10),
                    fontsize=30, color="white")
    screen.draw.text(f"Moedas: {jogador.moedas}/{len(moedas)}", topleft=(10, 40),
                    fontsize=30, color="white")

    if tempo_mensagem_moeda > 0:
        screen.draw.text("MOEDA COLETADA!", center=(LARGURA/2, 150),
                        fontsize=40, color=(255, 215, 0))


def desenhar_game_over():
    screen.fill((50, 50, 50))
    screen.draw.text("FIM DE JOGO", center=(LARGURA/2, ALTURA/2 - 50),
                    fontsize=60, color="red")
    screen.draw.text(f"Moedas Coletadas: {jogador.moedas}/{len(moedas)}",
                    center=(LARGURA/2, ALTURA/2 + 20), fontsize=40, color="white")
    screen.draw.text("Pressione ESC para voltar ao menu",
                    center=(LARGURA/2, ALTURA/2 + 80), fontsize=30, color="white")


def desenhar_instrucoes():
    screen.fill((40, 40, 80))
    screen.draw.text("INSTRUÇÕES", center=(LARGURA/2, 80),
                    fontsize=50, color="white")

    screen.draw.text("CONTROLES:", topleft=(150, 150),
                    fontsize=35, color=(100, 200, 255))
    screen.draw.text("← → Setas - Mover para esquerda/direita", topleft=(150, 200),
                    fontsize=25, color="white")
    screen.draw.text("ESPAÇO - Pular", topleft=(150, 240),
                    fontsize=25, color="white")
    screen.draw.text("ESC - Voltar ao menu (no fim do jogo)", topleft=(150, 280),
                    fontsize=25, color="white")

    screen.draw.text("OBJETIVO:", topleft=(150, 350),
                    fontsize=35, color=(255, 215, 0))
    screen.draw.text("• Coletar todas as 5 moedas douradas", topleft=(150, 400),
                    fontsize=25, color="white")
    screen.draw.text("• Evitar os inimigos vermelhos (eles tiram vida)", topleft=(150, 440),
                    fontsize=25, color="white")
    screen.draw.text("• Não cair das plataformas (você perde 1 vida)", topleft=(150, 480),
                    fontsize=25, color="white")
    screen.draw.text("• Você tem 3 vidas no total", topleft=(150, 520),
                    fontsize=25, color="white")

    screen.draw.text("Pressione ESC para voltar ao menu",
                    center=(LARGURA/2, 570), fontsize=25, color=(150, 150, 150))


def desenhar_vitoria():
    screen.fill((20, 80, 20))
    pulsacao = abs(math.sin(random.uniform(0, 2 * math.pi))) * 20
    screen.draw.text("PARABÉNS!", center=(LARGURA/2, ALTURA/2 - 80),
                    fontsize=70 + int(pulsacao), color=(255, 215, 0))
    screen.draw.text("Você coletou todas as moedas!", center=(LARGURA/2, ALTURA/2),
                    fontsize=40, color="white")
    screen.draw.text(f"Total de Moedas: {len(moedas)}/{len(moedas)}",
                    center=(LARGURA/2, ALTURA/2 + 60), fontsize=35, color=(255, 215, 0))
    screen.draw.text("Pressione ESC para voltar ao menu",
                    center=(LARGURA/2, ALTURA/2 + 120), fontsize=28, color=(150, 255, 150))


def tocar_efeito_sonoro(frequencia, duracao):
    if som_ligado:
        try:
            import pygame
            pygame.mixer.init()
            taxa_amostragem = 22050
            amplitude = 4096
            import numpy as np
            amostras = np.array([
                amplitude * np.sin(2.0 * np.pi * frequencia * x / taxa_amostragem)
                for x in range(int(duracao * taxa_amostragem))
            ]).astype(np.int16)
            som = pygame.sndarray.make_sound(amostras)
            som.play()
        except:
            pass


def on_mouse_move(pos):
    if estado_jogo == MENU:
        for botao in botoes_menu:
            botao.verificar_mouse_sobre(pos)


def on_mouse_down(pos):
    global estado_jogo, som_ligado, jogador, moedas, tempo_mensagem_moeda

    if estado_jogo == MENU:
        if botao_iniciar.foi_clicado(pos):
            estado_jogo = JOGANDO
            jogador = Jogador(100, 100)
            moedas = [
                Moeda(230, 400),
                Moeda(280, 400),
                Moeda(500, 300),
                Moeda(150, 200),
                Moeda(650, 400),
            ]
            tocar_efeito_sonoro(440, 0.1)

        elif botao_instrucoes.foi_clicado(pos):
            estado_jogo = INSTRUCOES
            tocar_efeito_sonoro(523, 0.1)

        elif botao_som.foi_clicado(pos):
            som_ligado = not som_ligado
            botao_som.texto = f"Som: {'LIGADO' if som_ligado else 'DESLIGADO'}"
            tocar_efeito_sonoro(330, 0.1)

        elif botao_sair.foi_clicado(pos):
            exit()


def on_key_down(key):
    global estado_jogo

    if (estado_jogo == FIM_DE_JOGO or
        estado_jogo == INSTRUCOES or
        estado_jogo == VITORIA) and key == keys.ESCAPE:
        estado_jogo = MENU
