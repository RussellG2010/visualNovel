from pygame import display, Rect, time, init, QUIT, quit
from pygame import event as events
from pygame import font
from drawing import drawRects
from wrapText import draw_text

init()
diologue = Rect(10, 400, 780, 190)
choices = Rect(600, 10, 190, 380)
animation = Rect(10, 10, 580, 380)
textFont = font.SysFont("arial", 25)
text = "hello guys how is it going for everyone on the entire planet right now. I am doing very good right now and have a good day. anyway im going to my favorite restauraunte and I am very cool by the way."
screen = display.set_mode((800, 600))
textSurface = textFont.render(text, True, (255, 0, 0))
textRect = textSurface.get_rect(center=diologue.center)

screen = display.set_mode((800, 600))
Clock = time.Clock()

running = True
while running:
    for event in events.get():
        if event.type == QUIT:
            running = False
    screen.fill((30, 30, 30))
    drawRects(screen, [diologue, choices, animation])
    draw_text(screen, text, diologue)
    display.flip()
    Clock.tick(15)
quit()
