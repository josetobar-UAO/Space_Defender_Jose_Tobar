# PANTALLAS

import pygame
from config import *
from utils import draw_text_shadow, draw_text, load_highscore, create_starfield, draw_starfield


_stars = []

def init():
    global _stars
    _stars = create_starfield(100)


#MENU PRINCIPAL
def draw_main_menu(screen):
    screen.fill(BLACK)
    draw_starfield(screen, _stars)

    # Título
    draw_text_shadow(screen, "SPACE DEFENDER", 64,
                     WIDTH // 2, 120, CYAN, center=True)

    # Subtítulo
    draw_text(screen, "Defiende la Tierra de la invasión alienígena",
              20, WIDTH // 2, 200, GRAY, center=True)

    # Opciones
    draw_text_shadow(screen, "[ ENTER ]  Jugar",       30, WIDTH // 2, 300, WHITE,  center=True)
    draw_text_shadow(screen, "[ I ]      Instrucciones", 30, WIDTH // 2, 350, WHITE,  center=True)
    draw_text_shadow(screen, "[ ESC ]    Salir",        30, WIDTH // 2, 400, WHITE,  center=True)

    # Puntaje máximo
    hs = load_highscore()
    draw_text(screen, f"Récord: {hs}", 22, WIDTH // 2, 480, YELLOW, center=True)

    pygame.display.flip()


#INSTRUCCIONES
def draw_instructions(screen):
    """Muestra los controles e información de los enemigos."""
    screen.fill(BLACK)
    draw_starfield(screen, _stars)

    draw_text_shadow(screen, "INSTRUCCIONES", 48, WIDTH // 2, 60, CYAN, center=True)

    lines = [
        ("CONTROLES", YELLOW, 36, 130),
        ("← →   Mover nave",              WHITE, 26, 180),
        ("ESPACIO  Disparar",              WHITE, 26, 210),
        ("P        Pausar",               WHITE, 26, 240),
        ("", WHITE, 26, 270),
        ("ENEMIGOS", YELLOW, 36, 290),
        ("Meteoro    — Enemigo normal  (+10 pts)",  RED,    24, 335),
        ("Ovni — Enemigo rápido  (+20 pts)",  ORANGE, 24, 365),
        ("Verde   — Tanque (3 vidas, +50 pts)", GREEN,  24, 395),
        ("", WHITE, 24, 430),
        ("Tienes 3 vidas. ¡No dejes pasar enemigos!", GRAY, 22, 460),
        ("[ ENTER ] para volver al menú", WHITE, 24, 510),
    ]

    for text, color, size, y in lines:
        if text:
            draw_text(screen, text, size, WIDTH // 2, y, color, center=True)

    pygame.display.flip()


#PAUSAR 
def draw_pause(screen):
    """Superpone una pantalla de pausa semitransparente."""
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 140))
    screen.blit(overlay, (0, 0))

    draw_text_shadow(screen, "PAUSA", 72, WIDTH // 2, HEIGHT // 2 - 60, YELLOW, center=True)
    draw_text(screen, "[ P ] Continuar  |  [ ESC ] Menú",
              28, WIDTH // 2, HEIGHT // 2 + 20, WHITE, center=True)

    pygame.display.flip()


#GAME OVER
def draw_game_over(screen, score, new_record=False):
    """Muestra la pantalla de fin de juego con puntaje y récord."""
    screen.fill(BLACK)
    draw_starfield(screen, _stars)

    draw_text_shadow(screen, "GAME OVER", 72, WIDTH // 2, 150, RED, center=True)

    draw_text(screen, f"Puntaje final: {score}", 36, WIDTH // 2, 260, WHITE,  center=True)

    if new_record:
        draw_text_shadow(screen, "¡NUEVO RÉCORD!", 32, WIDTH // 2, 320, YELLOW, center=True)
    else:
        hs = load_highscore()
        draw_text(screen, f"Récord: {hs}", 28, WIDTH // 2, 320, GRAY, center=True)

    draw_text(screen, "[ ENTER ] Jugar de nuevo  |  [ ESC ] Menú", 26, WIDTH // 2, 420, WHITE, center=True)

    pygame.display.flip()