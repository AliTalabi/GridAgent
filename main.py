import os

os.environ["SDL_VIDEO_CENTERED"] = "1"

import pgzrun
from pgzero.actor import Actor

WIDTH = 800
HEIGHT = 800
TITLE = 'GridAgent'

whites = [Actor("white_filled", (1000, 1000))]

chicken = Actor("black_filled")
chicken.pos = WIDTH/2, HEIGHT/2

def draw():
    screen.fill("green")
    chicken.draw()


def update():
    for white in whites:
        if chicken.colliderect(white):
            chicken.angle += 90

            if chicken.angle == 90:
                 chicken.x -= 10

            if chicken.angle == 180:
                chicken.y += 10

            if chicken.angle == 270:
                chicken.x += 10

            if chicken.angle == 360 or chicken.angle == 0:
                chicken.y -= 10
                chicken.angle = 0

        if not chicken.colliderect(white):
            whites.append(Actor("white_filled", chicken.pos))

            if chicken.angle == 90:
                chicken.x -= 10

            if chicken.angle == 180:
                chicken.y += 10

            if chicken.angle == 270:
                chicken.x += 10

            if chicken.angle == 360 or chicken.angle == 0:
                chicken.y -= 10
                chicken.angle = 0



pgzrun.go()
