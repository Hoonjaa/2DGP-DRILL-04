from pico2d import *

open_canvas()

character = load_image('spiderman_sheet.png')


def animation1():
    print('animation1')
    frame = 0
    for i in range(5):
        pass


def animation2():
    print('animation2')
    frame = 0
    for i in range(5):
        pass


def animation3():
    print('animation3')
    frame = 0
    for i in range(5):
        pass


def animation4():
    print('animation4')
    frame = 0
    for i in range(5):
        pass


while True:
    animation1()
    delay(1)
    animation2()
    delay(1)
    animation3()
    delay(1)
    animation4()
    delay(1)

close_canvas()