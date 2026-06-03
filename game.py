import pygame
import random

from player import Player
from bullet import Bullet
from enemigos import Enemy
from enemigos  import FastEnemy
from config import WIDTH, HEIGHT, WHITE

class Game:

    def __init__(self):

        self.background = pygame.image.load("assets/images/background.png").convert()

        self.background = pygame.transform.scale(self.background,(WIDTH, HEIGHT))

        self.player = Player()

        self.bullets = []

        self.enemies = []

        self.score = 0

        self.spawn_timer = 0

        self.font = pygame.font.SysFont("Arial", 30)

    def shoot(self):

        bullet = Bullet(
            self.player.rect.centerx,
            self.player.rect.top
        )

        self.bullets.append(bullet)

    def spawn_enemy(self):

        if random.random() < 0.8:
            self.enemies.append(
                Enemy()
            )
        else:
            self.enemies.append(
                FastEnemy()
            )

    def update(self):

        self.player.move()

        for bullet in self.bullets:
            bullet.update()

        for enemy in self.enemies:
            enemy.update()

        self.spawn_timer += 1

        if self.spawn_timer > 40:

            self.spawn_enemy()

            self.spawn_timer = 0

        self.check_collisions()

    def check_collisions(self):

        for bullet in self.bullets[:]:

            for enemy in self.enemies[:]:

                if bullet.rect.colliderect(enemy.rect):

                    self.bullets.remove(bullet)
                    self.enemies.remove(enemy)

                    self.score += 10

                    break

    def draw(self, screen):

        screen.blit(
            self.background,
            (0, 0)
        )

        self.player.draw(screen)

        for bullet in self.bullets:
            bullet.draw(screen)

        for enemy in self.enemies:
            enemy.draw(screen)
        score_text = self.font.render(f"Puntos: {self.score}",True,WHITE)

        screen.blit(score_text,(10, 10))