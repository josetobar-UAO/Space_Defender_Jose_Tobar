# main.py - Punto de entrada del juego Space Defender

import pygame
import sys
from config import *
from menu import init, draw_main_menu, draw_instructions, draw_pause, draw_game_over
from game import Game


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(TITLE)
    clock = pygame.time.Clock()

    init()   # inicializa menú (estrellas, etc.)

    # ── Estados ──────────────────────────────────────────────────────────
    MENU         = "menu"
    INSTRUCTIONS = "instructions"
    PLAYING      = "playing"
    PAUSED       = "paused"
    GAME_OVER    = "game_over"

    state = MENU
    game  = Game()

    # Bucle principal
    while True:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                # Menú principal
                if state == MENU:
                    if event.key == pygame.K_RETURN:
                        game.reset()
                        state = PLAYING
                    elif event.key == pygame.K_i:
                        state = INSTRUCTIONS
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()

                # Instrucciones 
                elif state == INSTRUCTIONS:
                    if event.key in (pygame.K_RETURN, pygame.K_ESCAPE):
                        state = MENU

                # Jugando
                elif state == PLAYING:
                    if event.key == pygame.K_SPACE:
                        game.shoot()
                    elif event.key == pygame.K_p:
                        state = PAUSED
                    elif event.key == pygame.K_ESCAPE:
                        state = MENU

                # Pausa
                elif state == PAUSED:
                    if event.key == pygame.K_p:
                        state = PLAYING
                    elif event.key == pygame.K_ESCAPE:
                        state = MENU

                # Game Over
                elif state == GAME_OVER:
                    if event.key == pygame.K_RETURN:
                        game.reset()
                        state = PLAYING
                    elif event.key == pygame.K_ESCAPE:
                        state = MENU

        # Dibujo según estado
        if state == MENU:
            draw_main_menu(screen)

        elif state == INSTRUCTIONS:
            draw_instructions(screen)

        elif state == PLAYING:
            game.update()
            game.draw(screen)

            if game.is_game_over():
                game.finish()
                state = GAME_OVER

            pygame.display.flip()

        elif state == PAUSED:
            game.draw(screen)          # fondo del juego detrás
            draw_pause(screen)

        elif state == GAME_OVER:
            draw_game_over(screen, game.score, game.new_record)


if __name__ == "__main__":
    main()