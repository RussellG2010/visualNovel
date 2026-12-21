from pygame.draw import rect
from pygame import Rect
def draw(screen, Rect, color):
    rect(screen, color, Rect)
def drawRects(screen, list, color=(0,0,0)):
    for item in list:
        draw(screen, item, color)
def getRects(amount):
    starty = 20
    x = 610
    rects = []
    for i in range(amount):
        rects.append(Rect(x, starty + (50 * i), 170, 40))
    return rects