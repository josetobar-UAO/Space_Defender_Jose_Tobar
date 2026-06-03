# bullet.py - Proyectil del jugador

import pygame
from config import *


class Bullet:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x - 3, y, 6, 16)
        self.color = YELLOW

    def update(self):
        self.rect.y -= BULLET_SPEED

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect, border_radius=3)
        # Efecto de brillo
        pygame.draw.rect(screen, WHITE,
                         pygame.Rect(self.rect.x + 1, self.rect.y, 4, 6),
                         border_radius=2)