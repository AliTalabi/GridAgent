import os

os.environ["SDL_VIDEO_CENTERED"] = "1"

import pgzrun

WIDTH = 800
HEIGHT = 800
TITLE = 'GridAgent'

def draw():
    screen.fill("green")

def update():
    pass

pgzrun.go()
