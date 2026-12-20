from pygame.draw import rect
def draw(screen, Rect):
    rect(screen, (0, 0, 0), Rect)
def drawRects( screen, list):
    for item in list:
        draw(screen, item)