import pygame
from config import *

class Bullet:

    def __init__(self, x, y):

        self.image = pygame.image.load(
            "assets/images/bullet.png"
        ).convert_alpha()

        self.image = pygame.transform.scale(
            self.image,
            (12, 30)
        )

        self.rect = self.image.get_rect()

        self.rect.centerx = x
        self.rect.bottom = y

    def update(self):

        self.rect.y -= BULLET_SPEED

    def draw(self, screen):

        screen.blit(
            self.image,
            self.rect
        )