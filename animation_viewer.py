from pico2d import *

open_canvas()

character = load_image('spiderman_sheet.png')


def animation1():
    print('animation1')
    frame = 0
    for i in range(5):
        for frame in range(6):
            clear_canvas()
            character.clip_draw(frame * 59, 332, 59, 70, 400, 300,236,280)
            update_canvas()
            frame = (frame + 1) % 6
            delay(0.05)


def animation2():
    print('animation2')
    frame_widths = [60, 65, 75, 66, 60, 70, 90, 64, 83, 88]
    for i in range(5):
        x = 0
        for frame in range(10):
            clear_canvas()
            character.clip_draw(x, 258, frame_widths[frame], 70, 400, 300, frame_widths[frame]*4, 280)
            update_canvas()
            x += frame_widths[frame]
            delay(0.05)


def animation3():
    print('animation3')
    frame_widths = [66, 60, 66, 100]
    for i in range(5):
        x = 0
        for frame in range(4):
            clear_canvas()
            character.clip_draw(x, 104, frame_widths[frame], 70, 400, 300, frame_widths[frame]*4, 280)
            update_canvas()
            x += frame_widths[frame]
            delay(0.1)


def animation4():
    print('animation4')
    frame_widths = [40, 43, 45, 40, 44, 42, 48]
    for i in range(5):
        x = 405
        for frame in range(7):
            clear_canvas()
            character.clip_draw(x, 0, frame_widths[frame], 79, 400, 300, frame_widths[frame] * 4, 316)
            update_canvas()
            x += frame_widths[frame]
            delay(0.1)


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