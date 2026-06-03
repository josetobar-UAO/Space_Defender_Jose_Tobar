import pygame
import sys

from config import *
from menu import *
from game import Game

pygame.init()

screen = pygame.display.set_mode(
    (WIDTH, HEIGHT)
)

pygame.display.set_caption(
    "Space Defender"
)

clock = pygame.time.Clock()

init()

MENU = 0
PLAYING = 1

state = MENU

game = Game()

while True:

    clock.tick(FPS)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            pygame.quit()
            sys.exit()

        if state == MENU:

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_RETURN:

                    state = PLAYING

                elif event.key == pygame.K_ESCAPE:

                    pygame.quit()
                    sys.exit()

        elif state == PLAYING:

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_SPACE:

                    game.shoot()

    if state == MENU:

        draw_main_menu(screen)

    elif state == PLAYING:

        screen.fill(BLACK)

        game.update()
        game.draw(screen)

    pygame.display.flip()