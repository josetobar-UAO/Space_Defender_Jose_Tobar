import pygame
from config import *

font = None

def init():

    global font

    font = pygame.font.SysFont(None, 60)


def draw_main_menu(screen):

    screen.fill(BLACK)

    title = font.render(
        "SPACE DEFENDER",
        True,
        WHITE
    )

    play = font.render(
        "ENTER - JUGAR",
        True,
        WHITE
    )

    quit_text = font.render(
        "ESC - SALIR",
        True,
        WHITE
    )

    screen.blit(title, (250,200))
    screen.blit(play, (300,300))
    screen.blit(quit_text, (300,380))