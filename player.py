import pygame
from config import *

class Player:

    def __init__(self):

        self.image = pygame.image.load(
            "assets/images/player.png"
        ).convert_alpha()

        self.image = pygame.transform.scale(
            self.image,
            (60, 60)
        )

        self.rect = self.image.get_rect()

        self.rect.centerx = WIDTH // 2
        self.rect.bottom = HEIGHT - 20

        self.speed = PLAYER_SPEED
        self.lives = 3

    def move(self):

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed

        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed

        self.rect.x = max(0, self.rect.x)
        self.rect.x = min(WIDTH - self.rect.width, self.rect.x)

    def draw(self, screen):

        screen.blit(
            self.image,
            self.rect
        )