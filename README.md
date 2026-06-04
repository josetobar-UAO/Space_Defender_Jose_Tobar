SPACE DEFENDER JOSE TOBAR 

Controlas una nave que debe defender la Tierra de tres tipos de enemigos. 
Cada enemigo que te toca te quita una vida.
Tienes 3 vidas, y la dificultad sube automáticamente cada 200 puntos. El objetivo es llegar lo más lejos posible y superar tu propio récord.

Existen 3 tipos de enemigos 

Normales - Meteoritos, mueren de 1 golpe, lentos, solo otorgan 10 puntos

Rapidos - Son naves rapidas, mueren de 1 golpe, otorgan 20 puntos. 

Tanques - son naves lentas, mueren de 3 golpes, cambian su color de acuerdo a su vida, otorgan 50 puntos.

ESTRUCTURA DEL PROYECTO

Space_Defender_Jose_Tobar/


├── main.py        # Bucle principal y manejo de estados

├── game.py        # Lógica del juego


├── player.py      # Clase de la nave del jugador


├── bullet.py      # Clase de los proyectiles


├── enemigos.py    # Los tres tipos de enemigos


├── menu.py        # Menú principal, instrucciones, pausa y game over


├── audio.py       # Música y efectos de sonido


├── utils.py       # Funciones reutilizables


├── config.py      # Constantes globales (velocidades, colores, tamaños)



├── assets/


│   ├── images/    # Sprites del juego

│   
│   └── audio/     # Música y efectos de sonido

│
└── data/
    |
    |highscore.txt  # Se genera automáticamente al jugar
    

FUNCIONES PRINCIPALES:

Separé las funciones en su propio módulo para no repetir código:

- draw_text / draw_text_shadow — renderizar texto en pantalla

- load_highscore / save_highscore — persistencia del récord en archivo

- check_bullet_enemy_collisions — detecta impactos usando hitboxes reducidas

- check_enemy_player_collisions — detecta si un enemigo toca al jugador

- remove_offscreen — limpia entidades fuera de pantalla

- create_starfield / draw_starfield — fondo estrellado animado

- draw_lives — muestra los íconos de vida en el HUD


NOTA: EN CASO DE NO ENCONTRAR LOS ARCHIVOS DE LAS IMAGENES. EL MISMO CODIGO CREA LOS SPRITES. 

INSTALACION 

git clone https://github.com/josetobar-UAO/Space_Defender_Jose_Tobar.git

cd Space_Defender_Jose_Tobar

pip install pygame

python main.py
