import pygame

WIDTH = 1000
HEIGHT = 700

FPS = 60

WHITE = (255,255,255)
BLACK = (0,0,0)
RED = (255,0,0)
GREEN = (0,255,0)
BLUE = (0,0,255)

PLAYER_SPEED = 7
BULLET_SPEED = 10

ENEMY_SPEED = 3
FAST_ENEMY_SPEED = 6

PLAYER_IMAGE = pygame.image.load(
    "assets/images/player.png"
).convert_alpha()

ENEMY_IMAGE = pygame.image.load(
    "assets/images/enemy.png"
).convert_alpha()

FAST_ENEMY_IMAGE = pygame.image.load(
    "assets/images/fast_enemy.png"
).convert_alpha()

BULLET_IMAGE = pygame.image.load(
    "assets/images/bullet.png"
).convert_alpha()