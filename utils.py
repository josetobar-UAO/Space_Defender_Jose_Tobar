#Funciones personalizadas de utilidad

import pygame
import os
from config import *


# TEXTO

def draw_text(surface, text, size, x, y, color=WHITE, center=False):
    font = pygame.font.SysFont("Arial", size, bold=True)
    rendered = font.render(text, True, color)
    rect = rendered.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    surface.blit(rendered, rect)


def draw_text_shadow(surface, text, size, x, y, color=WHITE, shadow_color=BLACK, center=False):
    draw_text(surface, text, size, x + 2, y + 2, shadow_color, center)
    draw_text(surface, text, size, x, y, color, center)


#PUNTAJE MAS ALTO
def load_highscore():
    os.makedirs("data", exist_ok=True)
    try:
        with open(HIGHSCORE_FILE, "r") as f:
            return int(f.read().strip())
    except (FileNotFoundError, ValueError):
        return 0


def save_highscore(score):
    os.makedirs("data", exist_ok=True)
    current = load_highscore()
    if score > current:
        with open(HIGHSCORE_FILE, "w") as f:
            f.write(str(score))
        return True   # nuevo récord
    return False


#VIDAS

def draw_lives(surface, lives, icon_surface, x=10, y=50):
    for i in range(lives):
        surface.blit(icon_surface, (x + i * 35, y))


#COLISIONES
def check_bullet_enemy_collisions(bullets, enemies):
    """
    Revisa colisiones entre balas y enemigos usando hitbox.
    Devuelve los puntos ganados en esta llamada.
    """
    score_gained = 0
    for bullet in bullets[:]:
        for enemy in enemies[:]:
            # Usa hitbox del enemigo para colisión justa
            if bullet.rect.colliderect(enemy.hitbox):
                bullets.remove(bullet)
                hit = enemy.take_hit()
                if hit:
                    score_gained += enemy.points
                    enemies.remove(enemy)
                break
    return score_gained


def check_enemy_player_collisions(enemies, player):
    """
    Revisa si algún enemigo tocó al jugador usando ambas hitboxes.
    Devuelve True si hubo colisión (y elimina al enemigo).
    """
    for enemy in enemies[:]:
        if enemy.hitbox.colliderect(player.hitbox):
            enemies.remove(enemy)
            return True
    return False


def remove_offscreen(entities):
    """Elimina entidades que salieron de la pantalla por abajo."""
    return [e for e in entities if e.rect.top <= HEIGHT]


#FONDO ESTRELLADO 
def create_starfield(num_stars=80):
    import random
    return [(random.randint(0, WIDTH), random.randint(0, HEIGHT),
             random.randint(1, 3)) for _ in range(num_stars)]


def draw_starfield(surface, stars):
    for x, y, size in stars:
        pygame.draw.circle(surface, WHITE, (x, y), size)