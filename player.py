#Nave del jugador

import pygame
from config import *


class Player:
    def __init__(self):
        try:
            self.image = pygame.image.load("assets/images/player.png").convert_alpha()
            self.image = pygame.transform.scale(self.image, (60, 60))
        except Exception:
            self.image = self._create_surface()

        self.rect = self.image.get_rect()
        self.rect.centerx = WIDTH // 2
        self.rect.bottom  = HEIGHT - 20

        self.hitbox = pygame.Rect(0, 0,int(self.rect.width  * 0.6), int(self.rect.height * 0.7))
        self._sync_hitbox()

        # Ícono de vida (versión pequeña)
        self.life_icon = pygame.transform.scale(self.image, (28, 28))

    def _create_surface(self):
        surf = pygame.Surface((60, 60), pygame.SRCALPHA)
        pygame.draw.polygon(surf, CYAN, [(30, 0), (0, 60), (60, 60)])
        pygame.draw.polygon(surf, BLUE, [(30, 10), (15, 50), (45, 50)])
        return surf

    def _sync_hitbox(self):
        """Mantiene la hitbox centrada sobre el sprite visual."""
        self.hitbox.center = self.rect.center

    def move(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT] and self.rect.right < WIDTH:
            self.rect.x += PLAYER_SPEED
        self._sync_hitbox()

    def draw(self, screen):
        screen.blit(self.image, self.rect)
        #pygame.draw.rect(screen, (255, 0, 0), self.hitbox, 1)

    def reset(self):
        self.rect.centerx = WIDTH // 2
        self.rect.bottom  = HEIGHT - 20
        self._sync_hitbox()