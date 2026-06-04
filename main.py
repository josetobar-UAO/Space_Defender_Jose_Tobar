#Punto de entrada del juego Space Defender

import pygame
import sys
from config import *
from menu import init as menu_init, draw_main_menu, draw_instructions, draw_pause, draw_game_over
from game import Game
import audio


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(TITLE)
    clock = pygame.time.Clock()

    menu_init()   # inicializa menú 
    audio.init()  # inicializa mixer
    audio.play_music("menu")

    # ESTADOS
    MENU         = "menu"
    INSTRUCTIONS = "instructions"
    PLAYING      = "playing"
    PAUSED       = "paused"
    GAME_OVER    = "game_over"

    state = MENU
    game  = Game()

    while True:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                #Menú principal 
                if state == MENU:
                    if event.key == pygame.K_RETURN:
                        game.reset()
                        audio.play_music("game")
                        state = PLAYING
                    elif event.key == pygame.K_i:
                        state = INSTRUCTIONS
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()

                #Instrucciones
                elif state == INSTRUCTIONS:
                    if event.key in (pygame.K_RETURN, pygame.K_ESCAPE):
                        state = MENU

                #Jugando 
                elif state == PLAYING:
                    if event.key == pygame.K_SPACE:
                        game.shoot()
                        audio.play_sfx("shoot")
                    elif event.key == pygame.K_p:
                        audio.pause_music()
                        state = PAUSED
                    elif event.key == pygame.K_ESCAPE:
                        audio.play_music("menu")
                        state = MENU

                #Pausa 
                elif state == PAUSED:
                    if event.key == pygame.K_p:
                        audio.resume_music()
                        state = PLAYING
                    elif event.key == pygame.K_ESCAPE:
                        audio.play_music("menu")
                        state = MENU

                #Game Over 
                elif state == GAME_OVER:
                    if event.key == pygame.K_RETURN:
                        game.reset()
                        audio.play_music("game")
                        state = PLAYING
                    elif event.key == pygame.K_ESCAPE:
                        audio.play_music("menu")
                        state = MENU

        # Lógica según estado
        if state == MENU:
            draw_main_menu(screen)

        elif state == INSTRUCTIONS:
            draw_instructions(screen)

        elif state == PLAYING:
            game.update()
            game.draw(screen)

            if game.is_game_over():
                game.finish()
                audio.play_music("game_over", loop=0)  # game over suena una sola vez
                state = GAME_OVER

            pygame.display.flip()

        elif state == PAUSED:
            game.draw(screen)
            draw_pause(screen)

        elif state == GAME_OVER:
            draw_game_over(screen, game.score, game.new_record)


if __name__ == "__main__":
    main()