# -*- coding: utf-8 -*-
"""
🐍 Jogo da Cobrinha para Crianças 🐍

Um jogo bem simples e colorido, feito para crianças pequenas:
- A cobrinha anda devagar
- Ela atravessa as paredes (não morre ao bater na borda)
- Se morder o próprio rabo, aparece uma mensagem amiga e dá pra tentar de novo
- A cada frutinha, ganha uma estrela ⭐

Como jogar:
    1. Instale o pygame:  pip install pygame
    2. Rode o jogo:       python jogo_cobrinha.py
    3. Use as SETAS do teclado para mover a cobrinha
"""

import random
import sys

import pygame

# ----------------------- Configurações do jogo -----------------------
TAMANHO_QUADRADO = 40          # quadrados grandes, fáceis de ver
LARGURA_TELA = 16              # quantos quadrados de largura
ALTURA_TELA = 12               # quantos quadrados de altura
VELOCIDADE_INICIAL = 4         # bem devagar, bom para crianças
VELOCIDADE_MAXIMA = 8          # nunca fica rápido demais

LARGURA = LARGURA_TELA * TAMANHO_QUADRADO
ALTURA = ALTURA_TELA * TAMANHO_QUADRADO

# Cores alegres (R, G, B)
COR_FUNDO_1 = (170, 215, 81)   # verde claro (tipo gramado)
COR_FUNDO_2 = (162, 209, 73)   # verde um pouquinho diferente (xadrez)
COR_COBRA = (66, 133, 244)     # azul
COR_CABECA = (25, 90, 200)     # azul mais escuro
COR_FRUTA = (231, 71, 29)      # vermelho (maçã)
COR_TEXTO = (255, 255, 255)    # branco
COR_SOMBRA = (60, 60, 60)      # cinza escuro

CIMA = (0, -1)
BAIXO = (0, 1)
ESQUERDA = (-1, 0)
DIREITA = (1, 0)


def sortear_fruta(cobra):
    """Escolhe um lugar livre para a frutinha aparecer."""
    while True:
        fruta = (random.randint(0, LARGURA_TELA - 1),
                 random.randint(0, ALTURA_TELA - 1))
        if fruta not in cobra:
            return fruta


def desenhar_fundo(tela):
    """Desenha um gramado xadrez bem bonitinho."""
    for x in range(LARGURA_TELA):
        for y in range(ALTURA_TELA):
            cor = COR_FUNDO_1 if (x + y) % 2 == 0 else COR_FUNDO_2
            pygame.draw.rect(tela, cor,
                             (x * TAMANHO_QUADRADO, y * TAMANHO_QUADRADO,
                              TAMANHO_QUADRADO, TAMANHO_QUADRADO))


def desenhar_cobra(tela, cobra):
    """Desenha a cobrinha com cantos arredondados e olhinhos na cabeça."""
    for i, (x, y) in enumerate(cobra):
        cor = COR_CABECA if i == 0 else COR_COBRA
        retangulo = pygame.Rect(x * TAMANHO_QUADRADO + 2,
                                y * TAMANHO_QUADRADO + 2,
                                TAMANHO_QUADRADO - 4,
                                TAMANHO_QUADRADO - 4)
        pygame.draw.rect(tela, cor, retangulo, border_radius=12)

    # Olhinhos na cabeça 👀
    cabeca_x, cabeca_y = cobra[0]
    centro_x = cabeca_x * TAMANHO_QUADRADO + TAMANHO_QUADRADO // 2
    centro_y = cabeca_y * TAMANHO_QUADRADO + TAMANHO_QUADRADO // 2
    for deslocamento in (-8, 8):
        pygame.draw.circle(tela, (255, 255, 255),
                           (centro_x + deslocamento, centro_y - 4), 6)
        pygame.draw.circle(tela, (0, 0, 0),
                           (centro_x + deslocamento, centro_y - 4), 3)


def desenhar_fruta(tela, fruta):
    """Desenha uma maçã redondinha com cabinho."""
    x, y = fruta
    centro = (x * TAMANHO_QUADRADO + TAMANHO_QUADRADO // 2,
              y * TAMANHO_QUADRADO + TAMANHO_QUADRADO // 2 + 2)
    pygame.draw.circle(tela, COR_FRUTA, centro, TAMANHO_QUADRADO // 2 - 6)
    # Cabinho da maçã
    pygame.draw.rect(tela, (110, 70, 30),
                     (centro[0] - 2, centro[1] - TAMANHO_QUADRADO // 2 + 2, 4, 8))
    # Folhinha
    pygame.draw.circle(tela, (60, 160, 60),
                       (centro[0] + 6, centro[1] - TAMANHO_QUADRADO // 2 + 6), 4)


def desenhar_estrela(tela, centro, raio):
    """Desenha uma estrelinha amarela (funciona em qualquer computador)."""
    import math
    pontos = []
    for i in range(10):
        angulo = math.pi / 2 + i * math.pi / 5
        r = raio if i % 2 == 0 else raio * 0.45
        pontos.append((centro[0] + r * math.cos(angulo),
                       centro[1] - r * math.sin(angulo)))
    pygame.draw.polygon(tela, (255, 200, 0), pontos)
    pygame.draw.polygon(tela, (200, 150, 0), pontos, 2)


def escrever(tela, texto, tamanho, posicao, centralizar=True):
    """Escreve um texto com sombra, para ficar fácil de ler."""
    fonte = pygame.font.SysFont("comicsansms,arial", tamanho, bold=True)
    sombra = fonte.render(texto, True, COR_SOMBRA)
    imagem = fonte.render(texto, True, COR_TEXTO)
    if centralizar:
        retangulo = imagem.get_rect(center=posicao)
    else:
        retangulo = imagem.get_rect(topleft=posicao)
    tela.blit(sombra, (retangulo.x + 2, retangulo.y + 2))
    tela.blit(imagem, retangulo)


def tela_de_recomeco(tela, estrelas):
    """Mostra uma mensagem amiga e espera a criança apertar uma tecla."""
    desenhar_fundo(tela)
    escrever(tela, "Ops! A cobrinha se mordeu!", 36, (LARGURA // 2, ALTURA // 2 - 60))
    escrever(tela, f"Você ganhou {estrelas} estrelas!", 32, (LARGURA // 2, ALTURA // 2))
    desenhar_estrela(tela, (LARGURA // 2, ALTURA // 2 - 110), 24)
    escrever(tela, "Aperte qualquer tecla para jogar de novo", 24,
             (LARGURA // 2, ALTURA // 2 + 60))
    pygame.display.flip()

    esperando = True
    while esperando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                esperando = False


def jogar():
    pygame.init()
    tela = pygame.display.set_mode((LARGURA, ALTURA))
    pygame.display.set_caption("🐍 Cobrinha Divertida 🐍")
    relogio = pygame.time.Clock()

    while True:  # cada volta deste laço é uma partida nova
        # A cobrinha começa no meio, com 3 pedacinhos
        cobra = [(LARGURA_TELA // 2, ALTURA_TELA // 2),
                 (LARGURA_TELA // 2 - 1, ALTURA_TELA // 2),
                 (LARGURA_TELA // 2 - 2, ALTURA_TELA // 2)]
        direcao = DIREITA
        proxima_direcao = DIREITA
        fruta = sortear_fruta(cobra)
        estrelas = 0
        velocidade = VELOCIDADE_INICIAL

        jogando = True
        while jogando:
            # ----- Teclado -----
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_UP and direcao != BAIXO:
                        proxima_direcao = CIMA
                    elif evento.key == pygame.K_DOWN and direcao != CIMA:
                        proxima_direcao = BAIXO
                    elif evento.key == pygame.K_LEFT and direcao != DIREITA:
                        proxima_direcao = ESQUERDA
                    elif evento.key == pygame.K_RIGHT and direcao != ESQUERDA:
                        proxima_direcao = DIREITA

            # ----- Mover a cobrinha -----
            direcao = proxima_direcao
            cabeca_x, cabeca_y = cobra[0]
            nova_cabeca = ((cabeca_x + direcao[0]) % LARGURA_TELA,
                           (cabeca_y + direcao[1]) % ALTURA_TELA)
            # O % faz a mágica: a cobrinha atravessa a parede e
            # aparece do outro lado, sem nunca bater!

            # Mordeu o próprio rabo?
            if nova_cabeca in cobra[:-1]:
                tela_de_recomeco(tela, estrelas)
                jogando = False
                continue

            cobra.insert(0, nova_cabeca)

            # Comeu a frutinha?
            if nova_cabeca == fruta:
                estrelas += 1
                fruta = sortear_fruta(cobra)
                # Fica um tiquinho mais rápido a cada 3 frutas
                if estrelas % 3 == 0 and velocidade < VELOCIDADE_MAXIMA:
                    velocidade += 1
            else:
                cobra.pop()  # se não comeu, o rabo anda junto

            # ----- Desenhar tudo -----
            desenhar_fundo(tela)
            desenhar_fruta(tela, fruta)
            desenhar_cobra(tela, cobra)
            desenhar_estrela(tela, (26, 26), 16)
            escrever(tela, f"{estrelas}", 32, (48, 8), centralizar=False)
            pygame.display.flip()

            relogio.tick(velocidade)


if __name__ == "__main__":
    jogar()
