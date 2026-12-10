import os
import pygame

os.environ["SDL_VIDEO_CENTERED"] = "1"

import pgzrun
from pgzero.actor import Actor
from pgzero import clock

WIDTH = 1920
HEIGHT = 1080
TITLE = 'GridAgent'


whites = [Actor("white_filled", (10000, 10000)), ]

angles = [0, 90, 180, 270]
angle_num = 0

chicken = Actor("black_filled2")
chicken.pos = WIDTH/2, HEIGHT/2

def check_algorithm():
    global angle_num

    for white in whites:
        if chicken.colliderect(white):

            white.pos = (10000, 10000)
            whites.remove(white)

            angle_num += 1
            chicken.angle = angles[angle_num % 4]

            if  chicken.angle == 0:
                chicken.y -= 10

            if chicken.angle == 90:
                chicken.x -= 10

            if chicken.angle == 180:
                chicken.y += 10

            if chicken.angle == 270:
                chicken.x += 10

            break

    else:
        white = Actor("white_filled", chicken.pos)
        whites.append(white)

        angle_num -= 1
        chicken.angle = angles[angle_num % 4]

        if chicken.angle == 0:
            chicken.y -= 10

        if chicken.angle == 90:
            chicken.x -= 10

        if chicken.angle == 180:
            chicken.y += 10

        if chicken.angle == 270:
            chicken.x += 10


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

def on_key_down(key):
    if key == keys.SPACE:
        check_algorithm()
        print(chicken.angle)

    if key == keys.F11:
        pygame.display.toggle_fullscreen()

# clock.schedule_interval(check_algorithm, 0.001)

pgzrun.go()
