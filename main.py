import os
import time
from random import randint

os.environ["SDL_VIDEO_CENTERED"] = "1"

import pgzrun
from pgzero.actor import Actor

WIDTH = 800
HEIGHT = 800
TITLE = 'GridAgent'


whites = []
for i in range(80):
    white_character = Actor("white_filled", (10000, 10000))
    whites.append(white_character)
chosen_whites = []
chosen_number = -1

chicken = Actor("black_filled")
chicken.pos = WIDTH/2, HEIGHT/2

def draw():
    screen.fill("green")
    chicken.draw()

    for white in whites:
        white.draw()


def update():
    global chosen_number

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

            while chosen_number not in chosen_whites:
                    chosen_number = randint(0, 79)

                    if chosen_number not in chosen_whites:
                        chosen_whites.append(chosen_number)

            whites[chosen_number].pos = chicken.pos

            if chicken.angle == 90:
                chicken.x -= 10

            if chicken.angle == 180:
                chicken.y += 10

            if chicken.angle == 270:
                chicken.x += 10

            if chicken.angle == 360 or chicken.angle == 0:
                chicken.y -= 10
                chicken.angle = 0

        print(chicken.pos)



pgzrun.go()
