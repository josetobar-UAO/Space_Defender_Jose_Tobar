# config.py - Configuración global del juego

# Pantalla
WIDTH = 800
HEIGHT = 600
FPS = 60
TITLE = "Space Defender"

# Colores
WHITE   = (255, 255, 255)
BLACK   = (0,   0,   0)
RED     = (220, 50,  50)
GREEN   = (50,  220, 50)
BLUE    = (50,  100, 220)
YELLOW  = (255, 220, 0)
CYAN    = (0,   220, 220)
GRAY    = (150, 150, 150)
ORANGE  = (255, 140, 0)

# Jugador
PLAYER_SPEED  = 6
PLAYER_LIVES  = 3
BULLET_SPEED  = 10

# Enemigos
ENEMY_SPEED      = 3
FAST_ENEMY_SPEED = 6
TANK_ENEMY_HP    = 3          # El Tank soporta 3 impactos

# Puntuación
SCORE_NORMAL = 10
SCORE_FAST   = 20
SCORE_TANK   = 50

# Archivos de datos
HIGHSCORE_FILE = "data/highscore.txt"