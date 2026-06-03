#Tipos de enemigos

import pygame
import random
from config import *


def _make_hitbox(rect, w_pct=0.65, h_pct=0.65):
    hb = pygame.Rect(0, 0, int(rect.width * w_pct), int(rect.height * h_pct))
    hb.center = rect.center
    return hb



class Enemy:
    def __init__(self):
        self.hp     = 1
        self.points = SCORE_NORMAL
        self.speed  = ENEMY_SPEED

        try:
            self.image = pygame.image.load("assets/images/enemy.png").convert_alpha()
            self.image = pygame.transform.scale(self.image, (50, 50))
        except Exception:
            self.image = self._create_surface()

        self.rect   = self.image.get_rect()
        self.rect.x = random.randint(0, WIDTH - self.rect.width)
        self.rect.y = -60
        self.hitbox = _make_hitbox(self.rect)

    def _create_surface(self):
        surf = pygame.Surface((50, 50), pygame.SRCALPHA)
        pygame.draw.polygon(surf, RED, [(25, 50), (0, 0), (50, 0)])
        pygame.draw.circle(surf, ORANGE, (25, 20), 10)
        return surf

    def _sync_hitbox(self):
        self.hitbox.center = self.rect.center

    def take_hit(self):
        self.hp -= 1
        return self.hp <= 0

    def update(self):
        self.rect.y += self.speed
        self._sync_hitbox()

    def draw(self, screen):
        screen.blit(self.image, self.rect)
        # pygame.draw.rect(screen, (0, 255, 0), self.hitbox, 1)  

class FastEnemy(Enemy):
    """Enemigo rápido: más veloz y vale más puntos."""

    def __init__(self):
        super().__init__()
        self.points = SCORE_FAST
        self.speed  = FAST_ENEMY_SPEED

        try:
            self.image = pygame.image.load("assets/images/fast_enemy.png").convert_alpha()
            self.image = pygame.transform.scale(self.image, (40, 40))
        except Exception:
            self.image = self._create_fast_surface()

        self.rect   = self.image.get_rect()
        self.rect.x = random.randint(0, WIDTH - self.rect.width)
        self.rect.y = -50
        self.hitbox = _make_hitbox(self.rect)

    def _create_fast_surface(self):
        surf = pygame.Surface((40, 40), pygame.SRCALPHA)
        pygame.draw.polygon(surf, ORANGE, [(20, 40), (0, 0), (40, 0)])
        pygame.draw.circle(surf, YELLOW, (20, 15), 8)
        return surf


# TANQUE

class TankEnemy(Enemy):
    """Lento pero aguanta 3 impactos. Cambia color con cada golpe."""

    def __init__(self):
        super().__init__()
        self.hp     = TANK_ENEMY_HP
        self.points = SCORE_TANK
        self.speed  = max(1, ENEMY_SPEED - 1)
        self.image  = self._draw_tank(self.hp)
        self.rect   = self.image.get_rect()
        self.rect.x = random.randint(0, WIDTH - self.rect.width)
        self.rect.y = -70
        self.hitbox = _make_hitbox(self.rect, 0.7, 0.6)

    def _draw_tank(self, hp):
        color_map = {3: (80, 200, 80), 2: (220, 180, 0), 1: (220, 60, 60)}
        color = color_map.get(hp, RED)
        surf = pygame.Surface((60, 60), pygame.SRCALPHA)
        pygame.draw.rect(surf, color, (5, 15, 50, 35), border_radius=6)
        pygame.draw.rect(surf, WHITE, (15, 5, 30, 20), border_radius=4)
        pygame.draw.rect(surf, GRAY,  (27, 0,  6, 10))
        return surf

    def take_hit(self):
        self.hp -= 1
        self.image = self._draw_tank(max(self.hp, 1))
        return self.hp <= 0

    def update(self):
        self.rect.y += self.speed
        self._sync_hitbox()

    def draw(self, screen):
        screen.blit(self.image, self.rect)
        # Barra de vida
        bar_w  = 50
        filled = int(bar_w * (self.hp / TANK_ENEMY_HP))
        pygame.draw.rect(screen, RED,   (self.rect.x + 5, self.rect.y - 10, bar_w,   6))
        pygame.draw.rect(screen, GREEN, (self.rect.x + 5, self.rect.y - 10, filled,  6))
        # pygame.draw.rect(screen, (0, 255, 0), self.hitbox, 1) 