import pygame
import os

MUSIC_FILES = {
    "menu":      "assets/audio/menu.mp3",
    "game":      "assets/audio/game.mp3",
    "game_over": "assets/audio/game_over.mp3",
}

SFX_FILES = {
    "shoot":    "assets/audio/shoot.mp3",
    "explode":  "assets/audio/explode.mp3",
    "lose_life": "assets/audio/lose_life.mp3",
}

_current_track = None
_sfx           = {}
_music_volume  = 0.5   # 0.0 a 1.0
_sfx_volume    = 0.7
_initialized   = False

def init():
    global _initialized
    try:
        pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
        _load_sfx()
        _initialized = True
    except Exception as e:
        print(f"No se pudo inicializar: {e}")
        _initialized = False

def _load_sfx():
    for name, path in SFX_FILES.items():
        if os.path.exists(path):
            try:
                _sfx[name] = pygame.mixer.Sound(path)
                _sfx[name].set_volume(_sfx_volume)
            except Exception as e:
                print(f"No se pudo cargar sfx '{name}': {e}")
        else:
            print(f"Efecto de sonido no encontrado: {path}")


def play_music(track, loop=-1, fade_ms=800):
    global _current_track, _initialized
    if not _initialized:
        return
    if track == _current_track:
        return  # ya está sonando esta pista, no reiniciar
 
    path = MUSIC_FILES.get(track)
    if not path or not os.path.exists(path):
        print(f"Música no encontrada: {path or track}")
        _current_track = None
        pygame.mixer.music.stop()
        return
 
    try:
        pygame.mixer.music.load(path)
        pygame.mixer.music.set_volume(_music_volume)
        pygame.mixer.music.play(loop, fade_ms=fade_ms)
        _current_track = track
    except Exception as e:
        print(f"Error al reproducir '{track}': {e}")
 
 
def stop_music(fade_ms=500):
    global _current_track
    if not _initialized:
        return
    pygame.mixer.music.fadeout(fade_ms)
    _current_track = None
 
 
def pause_music():
    if _initialized:
        pygame.mixer.music.pause()
 
 
def resume_music():
    if _initialized:
        pygame.mixer.music.unpause()
 
 
def set_music_volume(volume):
    global _music_volume
    _music_volume = max(0.0, min(1.0, volume))
    if _initialized:
        pygame.mixer.music.set_volume(_music_volume)
 
 
# EFECTOS
 
def play_sfx(name):
    if not _initialized:
        return
    sound = _sfx.get(name)
    if sound:
        sound.play()
 
 
def set_sfx_volume(volume):
    #Ajusta el volumen de todos los efectos. volume: 0.0 a 1.0
    global _sfx_volume
    _sfx_volume = max(0.0, min(1.0, volume))
    for sound in _sfx.values():
        sound.set_volume(_sfx_volume)