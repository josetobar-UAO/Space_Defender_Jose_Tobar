import pygame
import random

from config import *

class Enemy:

    def __init__(self):

        self.image = pygame.image.load(
            "assets/images/enemy.png"
        ).convert_alpha()

        self.image = pygame.transform.scale(
            self.image,
            (50, 50)
        )

        self.rect = self.image.get_rect()

        self.rect.x = random.randint(
            0,
            WIDTH - self.rect.width
        )

        self.rect.y = -50

        self.speed = ENEMY_SPEED

    def update(self):

        self.rect.y += self.speed

    def draw(self, screen):

        screen.blit(
            self.image,
            self.rect
        )
        
class FastEnemy(Enemy):

    def __init__(self):

        super().__init__()

        self.image = pygame.image.load(
            "assets/images/fast_enemy.png"
        ).convert_alpha()

        self.image = pygame.transform.scale(
            self.image,
            (50, 50)
        )

        self.speed = FAST_ENEMY_SPEED