#Lógica del juego

import pygame
import random
from player import Player
from bullet import Bullet
from enemigos import Enemy, FastEnemy, TankEnemy
from config import *
import audio
from utils import (
    draw_text,
    draw_lives,
    check_bullet_enemy_collisions,
    check_enemy_player_collisions,
    remove_offscreen,
    create_starfield,
    draw_starfield,
    save_highscore,
)


class Game:
    def __init__(self):
        self.player      = Player()
        self.bullets     = []
        self.enemies     = []
        self.score       = 0
        self.lives       = PLAYER_LIVES
        self.spawn_timer = 0
        self.level       = 1          # sube cada 200 puntos
        self.new_record  = False
        self.stars       = create_starfield(80)
        self.font        = pygame.font.SysFont("Arial", 28, bold=True)

        # Intentar cargar fondo; si falla, usar estrellas
        try:
            bg = pygame.image.load("assets/images/background.png").convert()
            self.background = pygame.transform.scale(bg, (WIDTH, HEIGHT))
        except Exception:
            self.background = None

    #ACCIONES DEL JUGADOE
    def shoot(self):
        bullet = Bullet(self.player.rect.centerx, self.player.rect.top)
        self.bullets.append(bullet)

    #GENERA ENEMIGOS

    def _spawn_interval(self):
        return max(20, 60 - self.level * 5)

    def spawn_enemy(self):
        #ELECCION DE ENEMIGOS AL AZAR
        roll = random.random()
        if self.level >= 3 and roll < 0.15:
            self.enemies.append(TankEnemy())
        elif roll < 0.30:
            self.enemies.append(FastEnemy())
        else:
            self.enemies.append(Enemy())

    #NIVEL
    def _update_level(self):
        new_level = 1 + self.score // 200
        if new_level > self.level:
            self.level = new_level

    # ACTU

    def update(self):
        #Actualiza todos los objetos del juego.
        self.player.move()

        for b in self.bullets:
            b.update()
        for e in self.enemies:
            e.update()

        # Disparos fuera de pantalla
        self.bullets = [b for b in self.bullets if b.rect.bottom > 0]

        # Enemigos que salen por abajo → simplemente desaparecen
        self.enemies = remove_offscreen(self.enemies)

        # Colisiones bala-enemigo
        points = check_bullet_enemy_collisions(self.bullets, self.enemies)
        if points:
            audio.play_sfx("explode")
        self.score += points

        # Colisión enemigo-jugador
        if check_enemy_player_collisions(self.enemies, self.player):
            audio.play_sfx("lose_life")
            self.lives -= 1

        self._update_level()

        # Spawn
        self.spawn_timer += 1
        if self.spawn_timer >= self._spawn_interval():
            self.spawn_enemy()
            self.spawn_timer = 0

    def is_game_over(self):
        return self.lives <= 0

    def finish(self):
        #GUARDA EL PUNTAJE
        self.new_record = save_highscore(self.score)

    #DIBUJAR
    def draw(self, screen):
        # Fondo
        if self.background:
            screen.blit(self.background, (0, 0))
        else:
            screen.fill(BLACK)
            draw_starfield(screen, self.stars)

        self.player.draw(screen)

        for b in self.bullets:
            b.draw(screen)
        for e in self.enemies:
            e.draw(screen)

        self._draw_hud(screen)

    def _draw_hud(self, screen):
        #Dibujamos score, vidas, nivel.
        draw_text(screen, f"Puntos: {self.score}", 26, 10, 10, WHITE)
        draw_text(screen, f"Nivel: {self.level}", 26, WIDTH - 130, 10, YELLOW)

        # Vidas
        draw_text(screen, "Vidas:", 22, 10, 50, WHITE)
        draw_lives(screen, self.lives, self.player.life_icon, x=80, y=48)

    #RESTEO
    def reset(self):
        self.bullets     = []
        self.enemies     = []
        self.score       = 0
        self.lives       = PLAYER_LIVES
        self.spawn_timer = 0
        self.level       = 1
        self.new_record  = False
        self.player.reset()