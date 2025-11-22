# ========================================
# JOGO DE PLATAFORMA - AVENTURA
# ========================================
# Este é um jogo onde você controla um herói
# que precisa coletar moedas e evitar inimigos!

# Importando bibliotecas necessárias
import math      # Para cálculos matemáticos
import random    # Para números aleatórios
from pygame import Rect  # Para criar retângulos (áreas de colisão)

# ========================================
# CONFIGURAÇÕES DA JANELA DO JOGO
# ========================================
LARGURA = 800   # Largura da janela em pixels
ALTURA = 600    # Altura da janela em pixels
TITULO = "Aventura Plataforma"  # Nome que aparece na janela

# ========================================
# ESTADOS DO JOGO
# ========================================
# O jogo pode estar em diferentes "telas"
MENU = "menu"                    # Tela do menu principal
JOGANDO = "jogando"              # Quando está jogando
FIM_DE_JOGO = "fim_de_jogo"     # Quando perde todas as vidas
INSTRUCOES = "instrucoes"        # Tela de instruções
VITORIA = "vitoria"              # Quando coleta todas as moedas

# Variáveis globais do jogo
estado_jogo = MENU           # Começa no menu
som_ligado = True            # Som começa ligado
tempo_mensagem_moeda = 0     # Timer para mostrar "MOEDA COLETADA!"


# ========================================
# CLASSE: SPRITE ANIMADO
# ========================================
# Esta classe serve de base para personagens que se mexem
# e têm animação (herói e inimigos)
class SpriteAnimado:
    """Classe base para criar personagens animados"""

    def __init__(self, x, y, quadros_parado, quadros_andando):
        """
        Inicializa um sprite animado
        x, y = posição inicial na tela
        quadros_parado = lista de imagens quando parado
        quadros_andando = lista de imagens quando andando
        """
        self.x = x  # Posição horizontal
        self.y = y  # Posição vertical

        # Listas com os quadros (frames) da animação
        self.quadros_parado = quadros_parado
        self.quadros_andando = quadros_andando

        # Controle da animação
        self.quadro_atual = 0        # Qual imagem está mostrando agora
        self.contador_animacao = 0   # Contador para trocar de imagem
        self.velocidade_animacao = 10  # Quantos frames até trocar de imagem

        # Estado do personagem
        self.esta_andando = False     # Está se movendo?
        self.olhando_direita = True   # Está olhando para direita?

    def atualizar_animacao(self):
        """
        Atualiza a animação do personagem
        Troca de imagem automaticamente
        """
        self.contador_animacao += 1

        # Quando o contador chega na velocidade, troca de quadro
        if self.contador_animacao >= self.velocidade_animacao:
            self.contador_animacao = 0

            # Escolhe os quadros certos (andando ou parado)
            quadros = self.quadros_andando if self.esta_andando else self.quadros_parado

            # Avança para o próximo quadro (volta ao primeiro quando termina)
            self.quadro_atual = (self.quadro_atual + 1) % len(quadros)

    def pegar_imagem_atual(self):
        """Retorna o nome da imagem atual da animação"""
        quadros = self.quadros_andando if self.esta_andando else self.quadros_parado
        return quadros[self.quadro_atual]


# ========================================
# CLASSE: JOGADOR (HERÓI)
# ========================================
class Jogador(SpriteAnimado):
    """O personagem que você controla no jogo"""

    def __init__(self, x, y):
        """Cria o jogador na posição inicial"""
        # Chama o construtor da classe pai (SpriteAnimado)
        super().__init__(x, y, ["heroi_parado"], ["heroi_andando1", "heroi_andando2"])

        # Tamanho do jogador
        self.largura = 32   # Largura em pixels
        self.altura = 48    # Altura em pixels

        # Velocidades de movimento
        self.velocidade_x = 0  # Velocidade horizontal
        self.velocidade_y = 0  # Velocidade vertical
        self.velocidade = 3    # Velocidade ao andar
        self.forca_pulo = 12   # Força do pulo
        self.gravidade = 0.6   # Quanto cai por frame

        # Estado do jogador
        self.no_chao = False  # Está tocando o chão?
        self.vidas = 3        # Número de vidas
        self.moedas = 0       # Quantas moedas coletou

    def mover(self, direcao):
        """
        Move o jogador para esquerda (-1) ou direita (1)
        direcao = -1 (esquerda), 0 (parado), 1 (direita)
        """
        self.velocidade_x = direcao * self.velocidade
        self.esta_andando = abs(direcao) > 0  # Está andando se direcao não é zero

        # Atualiza a direção que está olhando
        if direcao != 0:
            self.olhando_direita = direcao > 0

    def pular(self):
        """Faz o jogador pular (só se estiver no chão)"""
        if self.no_chao:
            self.velocidade_y = -self.forca_pulo  # Velocidade negativa = sobe
            tocar_efeito_sonoro(600, 0.05)  # Som de pulo

    def atualizar(self, plataformas):
        """
        Atualiza a posição e física do jogador
        plataformas = lista de plataformas para verificar colisão
        """
        # Aplica gravidade (faz cair)
        self.velocidade_y += self.gravidade

        # Move o jogador baseado nas velocidades
        self.x += self.velocidade_x
        self.y += self.velocidade_y

        # Verifica colisão com plataformas
        self.no_chao = False
        retangulo_jogador = Rect(self.x, self.y, self.largura, self.altura)

        for plataforma in plataformas:
            if retangulo_jogador.colliderect(plataforma):
                # Se está caindo e bateu em uma plataforma
                if self.velocidade_y > 0:
                    self.y = plataforma.top - self.altura  # Coloca em cima
                    self.velocidade_y = 0
                    self.no_chao = True
                # Se está subindo e bateu na plataforma
                elif self.velocidade_y < 0:
                    self.y = plataforma.bottom  # Coloca embaixo
                    self.velocidade_y = 0

        # Mantém o jogador dentro da tela (não pode sair pelas laterais)
        self.x = max(0, min(LARGURA - self.largura, self.x))

        # Se caiu do mapa, perde uma vida e volta ao início
        if self.y > ALTURA:
            self.vidas -= 1
            self.x = 100
            self.y = 100
            self.velocidade_y = 0

        # Atualiza a animação
        self.atualizar_animacao()

    def pegar_retangulo(self):
        """Retorna o retângulo de colisão do jogador"""
        return Rect(self.x, self.y, self.largura, self.altura)


# ========================================
# CLASSE: INIMIGO
# ========================================
class Inimigo(SpriteAnimado):
    """Inimigo que patrulha entre dois pontos"""

    def __init__(self, x, y, inicio_patrulha, fim_patrulha):
        """
        Cria um inimigo que anda entre dois pontos
        inicio_patrulha = posição X onde começa a andar
        fim_patrulha = posição X onde termina e volta
        """
        super().__init__(x, y, ["inimigo_parado"], ["inimigo_andando1", "inimigo_andando2"])

        # Tamanho do inimigo
        self.largura = 32
        self.altura = 32

        # Área de patrulha
        self.inicio_patrulha = inicio_patrulha
        self.fim_patrulha = fim_patrulha

        # Movimento
        self.velocidade = 1.5   # Velocidade de movimento
        self.direcao = 1        # 1 = direita, -1 = esquerda
        self.esta_andando = True  # Sempre está andando

    def atualizar(self):
        """Atualiza a posição do inimigo (patrulha)"""
        # Move na direção atual
        self.x += self.velocidade * self.direcao

        # Se chegou no fim da patrulha, inverte a direção
        if self.x >= self.fim_patrulha:
            self.direcao = -1  # Vai para esquerda
            self.olhando_direita = False
        elif self.x <= self.inicio_patrulha:
            self.direcao = 1   # Vai para direita
            self.olhando_direita = True

        # Atualiza animação
        self.atualizar_animacao()

    def pegar_retangulo(self):
        """Retorna o retângulo de colisão do inimigo"""
        return Rect(self.x, self.y, self.largura, self.altura)


# ========================================
# CLASSE: MOEDA
# ========================================
class Moeda:
    """Moeda coletável que o jogador precisa pegar"""

    def __init__(self, x, y):
        """Cria uma moeda na posição x, y"""
        self.x = x
        self.y = y
        self.largura = 20
        self.altura = 20
        self.coletada = False  # Foi coletada?
        self.animacao = 0      # Valor para fazer efeito de flutuação

    def atualizar(self):
        """Atualiza a animação da moeda (sobe e desce)"""
        self.animacao = (self.animacao + 0.1) % (2 * math.pi)

    def pegar_retangulo(self):
        """Retorna o retângulo de colisão da moeda"""
        return Rect(self.x, self.y, self.largura, self.altura)


# ========================================
# CLASSE: BOTÃO
# ========================================
class Botao:
    """Botão clicável do menu"""

    def __init__(self, x, y, largura, altura, texto):
        """Cria um botão com texto"""
        self.retangulo = Rect(x, y, largura, altura)
        self.texto = texto
        self.esta_sobre = False  # Mouse está em cima?

    def verificar_mouse_sobre(self, posicao_mouse):
        """Verifica se o mouse está sobre o botão"""
        self.esta_sobre = self.retangulo.collidepoint(posicao_mouse)

    def foi_clicado(self, posicao_mouse):
        """Verifica se o botão foi clicado"""
        return self.retangulo.collidepoint(posicao_mouse)


# ========================================
# CRIANDO OS OBJETOS DO JOGO
# ========================================

# Cria o jogador na posição inicial
jogador = Jogador(100, 100)

# Cria as plataformas (chão e plataformas do ar)
plataformas = [
    Rect(0, 550, 800, 50),      # Chão
    Rect(200, 450, 150, 20),    # Plataforma 1
    Rect(450, 350, 150, 20),    # Plataforma 2
    Rect(100, 250, 150, 20),    # Plataforma 3
    Rect(600, 450, 150, 20),    # Plataforma 4
]

# Cria os inimigos (cada um patrulha entre dois pontos)
inimigos = [
    Inimigo(220, 418, 200, 330),   # Inimigo 1
    Inimigo(470, 318, 450, 580),   # Inimigo 2
]

# Cria as moedas em diferentes posições
moedas = [
    Moeda(230, 400),
    Moeda(280, 400),
    Moeda(500, 300),
    Moeda(150, 200),
    Moeda(650, 400),
]

# Cria os botões do menu
botao_iniciar = Botao(300, 180, 200, 50, "Iniciar Jogo")
botao_instrucoes = Botao(300, 250, 200, 50, "Instruções")
botao_som = Botao(300, 320, 200, 50, "Som: LIGADO")
botao_sair = Botao(300, 390, 200, 50, "Sair")
botoes_menu = [botao_iniciar, botao_instrucoes, botao_som, botao_sair]


# ========================================
# FUNÇÃO: ATUALIZAR JOGO
# ========================================
def update():
    """
    Função principal de atualização do jogo
    É chamada automaticamente 60 vezes por segundo
    """
    global estado_jogo, tempo_mensagem_moeda

    # Se estiver jogando, atualiza tudo
    if estado_jogo == JOGANDO:
        # Diminui o timer da mensagem de moeda coletada
        tempo_mensagem_moeda = max(0, tempo_mensagem_moeda - 1)

        # Controla o movimento do jogador com as setas do teclado
        direcao = 0
        if keyboard.left:   # Seta esquerda
            direcao = -1
        elif keyboard.right:  # Seta direita
            direcao = 1
        jogador.mover(direcao)

        # Pula quando aperta espaço
        if keyboard.space:
            jogador.pular()

        # Atualiza a física do jogador
        jogador.atualizar(plataformas)

        # Atualiza cada inimigo
        for inimigo in inimigos:
            inimigo.atualizar()

            # Verifica se o jogador tocou no inimigo
            if jogador.pegar_retangulo().colliderect(inimigo.pegar_retangulo()):
                jogador.vidas -= 1  # Perde uma vida
                jogador.x = 100     # Volta para posição inicial
                jogador.y = 100
                tocar_efeito_sonoro(200, 0.2)  # Som de dano

        # Atualiza e verifica coleta de moedas
        for moeda in moedas:
            if not moeda.coletada:  # Se ainda não foi coletada
                moeda.atualizar()

                # Verifica se o jogador pegou a moeda
                if jogador.pegar_retangulo().colliderect(moeda.pegar_retangulo()):
                    moeda.coletada = True     # Marca como coletada
                    jogador.moedas += 1       # Aumenta contador
                    tempo_mensagem_moeda = 60  # Mostra mensagem por 1 segundo
                    tocar_efeito_sonoro(800, 0.1)  # Som de moeda

                    # Se coletou todas as moedas, GANHOU!
                    if jogador.moedas >= len(moedas):
                        estado_jogo = VITORIA
                        tocar_efeito_sonoro(1000, 0.3)  # Som de vitória

        # Verifica se perdeu todas as vidas
        if jogador.vidas <= 0:
            estado_jogo = FIM_DE_JOGO


# ========================================
# FUNÇÃO: DESENHAR TELA
# ========================================
def draw():
    """
    Função que desenha tudo na tela
    É chamada automaticamente após o update()
    """
    screen.clear()  # Limpa a tela

    # Desenha a tela correspondente ao estado atual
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


# ========================================
# FUNÇÃO: DESENHAR MENU
# ========================================
def desenhar_menu():
    """Desenha o menu principal"""
    # Preenche o fundo com azul
    screen.fill((50, 100, 150))

    # Desenha o título do jogo
    screen.draw.text("AVENTURA PLATAFORMA", center=(LARGURA/2, 100),
                     fontsize=50, color="white")

    # Desenha cada botão
    for botao in botoes_menu:
        # Muda a cor se o mouse está sobre o botão
        cor = (100, 200, 100) if botao.esta_sobre else (70, 140, 70)
        screen.draw.filled_rect(botao.retangulo, cor)

        # Desenha o texto do botão
        screen.draw.text(botao.texto, center=botao.retangulo.center,
                        fontsize=30, color="white")


# ========================================
# FUNÇÃO: DESENHAR JOGO
# ========================================
def desenhar_jogo():
    """Desenha a tela do jogo (enquanto está jogando)"""
    # Céu azul
    screen.fill((135, 206, 235))

    # Desenha as plataformas (marrom)
    for plataforma in plataformas:
        screen.draw.filled_rect(plataforma, (101, 67, 33))

    # Desenha as moedas (douradas) com animação de flutuação
    for moeda in moedas:
        if not moeda.coletada:  # Só desenha se não foi coletada
            # Calcula movimento para cima e para baixo
            movimento_vertical = math.sin(moeda.animacao) * 3
            screen.draw.filled_circle(
                (moeda.x + 10, moeda.y + 10 + movimento_vertical),
                10, (255, 215, 0)
            )

    # Desenha o jogador (azul)
    cor_jogador = (0, 150, 255) if jogador.olhando_direita else (0, 100, 200)
    screen.draw.filled_rect(jogador.pegar_retangulo(), cor_jogador)

    # Desenha os inimigos (vermelho)
    for inimigo in inimigos:
        cor_inimigo = (255, 50, 50) if inimigo.olhando_direita else (200, 30, 30)
        screen.draw.filled_rect(inimigo.pegar_retangulo(), cor_inimigo)

    # Desenha a interface (vidas e moedas)
    screen.draw.text(f"Vidas: {jogador.vidas}", topleft=(10, 10),
                    fontsize=30, color="white")
    screen.draw.text(f"Moedas: {jogador.moedas}/{len(moedas)}", topleft=(10, 40),
                    fontsize=30, color="white")

    # Se coletou uma moeda recentemente, mostra mensagem
    if tempo_mensagem_moeda > 0:
        screen.draw.text("MOEDA COLETADA!", center=(LARGURA/2, 150),
                        fontsize=40, color=(255, 215, 0))


# ========================================
# FUNÇÃO: DESENHAR FIM DE JOGO
# ========================================
def desenhar_game_over():
    """Desenha a tela de Game Over (perdeu)"""
    screen.fill((50, 50, 50))  # Fundo cinza escuro

    # Mensagem de fim de jogo
    screen.draw.text("FIM DE JOGO", center=(LARGURA/2, ALTURA/2 - 50),
                    fontsize=60, color="red")

    # Mostra quantas moedas conseguiu coletar
    screen.draw.text(f"Moedas Coletadas: {jogador.moedas}/{len(moedas)}",
                    center=(LARGURA/2, ALTURA/2 + 20), fontsize=40, color="white")

    # Instrução para voltar ao menu
    screen.draw.text("Pressione ESC para voltar ao menu",
                    center=(LARGURA/2, ALTURA/2 + 80), fontsize=30, color="white")


# ========================================
# FUNÇÃO: DESENHAR INSTRUÇÕES
# ========================================
def desenhar_instrucoes():
    """Desenha a tela de instruções"""
    screen.fill((40, 40, 80))  # Fundo azul escuro

    # Título
    screen.draw.text("INSTRUÇÕES", center=(LARGURA/2, 80),
                    fontsize=50, color="white")

    # Seção de controles
    screen.draw.text("CONTROLES:", topleft=(150, 150),
                    fontsize=35, color=(100, 200, 255))
    screen.draw.text("← → Setas - Mover para esquerda/direita", topleft=(150, 200),
                    fontsize=25, color="white")
    screen.draw.text("ESPAÇO - Pular", topleft=(150, 240),
                    fontsize=25, color="white")
    screen.draw.text("ESC - Voltar ao menu (no fim do jogo)", topleft=(150, 280),
                    fontsize=25, color="white")

    # Seção de objetivos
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

    # Rodapé
    screen.draw.text("Pressione ESC para voltar ao menu",
                    center=(LARGURA/2, 570), fontsize=25, color=(150, 150, 150))


# ========================================
# FUNÇÃO: DESENHAR VITÓRIA
# ========================================
def desenhar_vitoria():
    """Desenha a tela de vitória (coletou todas as moedas)"""
    screen.fill((20, 80, 20))  # Fundo verde

    # Efeito de pulsação no texto
    pulsacao = abs(math.sin(random.uniform(0, 2 * math.pi))) * 20

    # Mensagem de parabéns animada
    screen.draw.text("PARABÉNS!", center=(LARGURA/2, ALTURA/2 - 80),
                    fontsize=70 + int(pulsacao), color=(255, 215, 0))

    screen.draw.text("Você coletou todas as moedas!", center=(LARGURA/2, ALTURA/2),
                    fontsize=40, color="white")

    screen.draw.text(f"Total de Moedas: {len(moedas)}/{len(moedas)}",
                    center=(LARGURA/2, ALTURA/2 + 60), fontsize=35, color=(255, 215, 0))

    screen.draw.text("Pressione ESC para voltar ao menu",
                    center=(LARGURA/2, ALTURA/2 + 120), fontsize=28, color=(150, 255, 150))


# ========================================
# FUNÇÃO: TOCAR EFEITO SONORO
# ========================================
def tocar_efeito_sonoro(frequencia, duracao):
    """
    Toca um som simples (beep)
    frequencia = tom do som (mais alto = mais agudo)
    duracao = quanto tempo o som dura em segundos
    """
    if som_ligado:  # Só toca se o som estiver ligado
        try:
            import pygame
            pygame.mixer.init()

            # Configurações do som
            taxa_amostragem = 22050
            amplitude = 4096

            import numpy as np
            # Cria as amostras do som usando seno (onda sonora)
            amostras = np.array([
                amplitude * np.sin(2.0 * np.pi * frequencia * x / taxa_amostragem)
                for x in range(int(duracao * taxa_amostragem))
            ]).astype(np.int16)

            # Cria e toca o som
            som = pygame.sndarray.make_sound(amostras)
            som.play()
        except:
            pass  # Se der erro, ignora (sem som)


# ========================================
# FUNÇÃO: MOUSE SE MOVEU
# ========================================
def on_mouse_move(pos):
    """
    Chamada quando o mouse se move
    pos = posição (x, y) do mouse
    """
    if estado_jogo == MENU:
        # Verifica se o mouse está sobre algum botão
        for botao in botoes_menu:
            botao.verificar_mouse_sobre(pos)


# ========================================
# FUNÇÃO: MOUSE FOI CLICADO
# ========================================
def on_mouse_down(pos):
    """
    Chamada quando o mouse é clicado
    pos = posição (x, y) onde clicou
    """
    global estado_jogo, som_ligado, jogador, moedas, tempo_mensagem_moeda

    if estado_jogo == MENU:
        # Verifica qual botão foi clicado

        if botao_iniciar.foi_clicado(pos):
            # Inicia o jogo
            estado_jogo = JOGANDO
            jogador = Jogador(100, 100)  # Cria um novo jogador

            # Recria todas as moedas
            moedas = [
                Moeda(230, 400),
                Moeda(280, 400),
                Moeda(500, 300),
                Moeda(150, 200),
                Moeda(650, 400),
            ]
            tocar_efeito_sonoro(440, 0.1)  # Som de clique

        elif botao_instrucoes.foi_clicado(pos):
            # Vai para tela de instruções
            estado_jogo = INSTRUCOES
            tocar_efeito_sonoro(523, 0.1)

        elif botao_som.foi_clicado(pos):
            # Liga/desliga o som
            som_ligado = not som_ligado
            botao_som.texto = f"Som: {'LIGADO' if som_ligado else 'DESLIGADO'}"
            tocar_efeito_sonoro(330, 0.1)

        elif botao_sair.foi_clicado(pos):
            # Fecha o jogo
            exit()


# ========================================
# FUNÇÃO: TECLA FOI PRESSIONADA
# ========================================
def on_key_down(key):
    """
    Chamada quando uma tecla é pressionada
    key = qual tecla foi pressionada
    """
    global estado_jogo

    # ESC volta ao menu (nas telas de fim de jogo, instruções ou vitória)
    if (estado_jogo == FIM_DE_JOGO or
        estado_jogo == INSTRUCOES or
        estado_jogo == VITORIA) and key == keys.ESCAPE:
        estado_jogo = MENU
