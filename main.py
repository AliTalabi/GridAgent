import os
import time
from random import randint

os.environ["SDL_VIDEO_CENTERED"] = "1"

import pgzrun
from pgzero.actor import Actor
from pgzero import clock

WIDTH = 800
HEIGHT = 800
TITLE = 'GridAgent'


whites = [Actor("white_filled", (10000, 10000)), ]

chicken = Actor("black_filled")
chicken.pos = WIDTH/2, HEIGHT/2

def check_algorithm():
    for white in whites:
        if chicken.colliderect(white):

            white.pos = (10000, 10000)
            whites.remove(white)

            chicken.angle += 90

            if chicken.angle == 0 or chicken.angle == 360:
                chicken.y -= 10
                chicken.angle = 0

            if chicken.angle == 90:
                chicken.x -= 10

            if chicken.angle == 180:
                chicken.y += 10

            if chicken.angle == 270:
                chicken.x += 10

    else:
        white = Actor("white_filled", chicken.pos)
        whites.append(white)

        chicken.angle -= 90

        if chicken.angle == 0 or abs(chicken.angle) == 360:
            chicken.y -= 10
            chicken.angle = 0

        if abs(chicken.angle) == 90:
            chicken.x += 10

        if abs(chicken.angle) == 180:
            chicken.y += 10

        if abs(chicken.angle) == 270:
            chicken.x -= 10


def draw():
    screen.fill("darkgreen")

    for white in whites:
        white.draw()

    chicken.draw()


def update():
    if keyboard.up:
        chicken.y += 4

        for white in whites:
            white.y += 4

    if keyboard.down:
        chicken.y -= 4

        for white in whites:
            white.y -= 4

    if keyboard.right:
        chicken.x -= 4

        for white in whites:
            white.x -= 4

    if keyboard.left:
        chicken.x += 4

        for white in whites:
            white.x += 4

clock.schedule_interval(check_algorithm, 0.01)

pgzrun.go()
