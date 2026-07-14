import pygame
import random

WIDTH = 1000
HEIGHT = 700
CELL_SIZE = 10
ROWS = HEIGHT // CELL_SIZE
COLS = WIDTH // CELL_SIZE
FPS = 10

BLACK = (20, 20, 20)
WHITE = (240, 240, 240)
GRAY = (60, 60, 60)
GREEN = (0, 220, 120)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Juego de la Vida - Conway")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 20)

def crear_tablero():
    return [[0 for _ in range(COLS)] for _ in range(ROWS)]
tablero = crear_tablero()


def dibujar():
    screen.fill(BLACK)
    for fila in range(ROWS):
        for col in range(COLS):
            x = col * CELL_SIZE
            y = fila * CELL_SIZE
            if tablero[fila][col]:
                pygame.draw.rect(
                    screen,
                    GREEN,
                    (x, y, CELL_SIZE, CELL_SIZE)
                )
            pygame.draw.rect(
                screen,
                GRAY,
                (x, y, CELL_SIZE, CELL_SIZE),
                1
            )
    texto = font.render(
        "ESPACIO: Iniciar/Pausa | C: Limpiar | R: Aleatorio | +/- Velocidad",
        True,
        WHITE,
    )
    screen.blit(texto, (10, 10))
    pygame.display.flip()

def vecinos(fila, col):
    total = 0
    for df in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if df == 0 and dc == 0:
                continue
            nf = fila + df
            nc = col + dc
            if 0 <= nf < ROWS and 0 <= nc < COLS:
                total += tablero[nf][nc]
    return total

def actualizar():
    global tablero
    nuevo = crear_tablero()
    for fila in range(ROWS):
        for col in range(COLS):
            vivos = vecinos(fila, col)
            if tablero[fila][col]:
                if vivos == 2 or vivos == 3:
                    nuevo[fila][col] = 1
            else:
                if vivos == 3:
                    nuevo[fila][col] = 1
    tablero = nuevo

def aleatorio():
    global tablero
    tablero = [
        [random.choice([0, 1]) for _ in range(COLS)]
        for _ in range(ROWS)
    ]

ejecutando = True
simulando = False
while ejecutando:
    clock.tick(FPS)
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False
        elif evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE:
                simulando = not simulando
            elif evento.key == pygame.K_c:
                tablero = crear_tablero()
            elif evento.key == pygame.K_r:
                aleatorio()
            elif evento.key == pygame.K_PLUS or evento.key == pygame.K_KP_PLUS:
                FPS += 2
            elif evento.key == pygame.K_MINUS or evento.key == pygame.K_KP_MINUS:
                FPS = max(1, FPS - 2)
        if not simulando:
            if pygame.mouse.get_pressed()[0]:
                x, y = pygame.mouse.get_pos()
                col = x // CELL_SIZE
                fila = y // CELL_SIZE
                if 0 <= fila < ROWS and 0 <= col < COLS:
                    tablero[fila][col] = 1
            if pygame.mouse.get_pressed()[2]:
                x, y = pygame.mouse.get_pos()
                col = x // CELL_SIZE
                fila = y // CELL_SIZE
                if 0 <= fila < ROWS and 0 <= col < COLS:
                    tablero[fila][col] = 0
    if simulando:
        actualizar()
    dibujar()
pygame.quit()
