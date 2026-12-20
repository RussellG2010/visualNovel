from pygame import display, Rect, time, init, QUIT, quit
from pygame import event as events
from pygame import font
from drawing import drawRects
from wrapText import draw_text
import json

init()
# Screen for the game
screen = display.set_mode((800, 600))
#Format for game
diologue = Rect(10, 400, 780, 190)
choices = Rect(600, 10, 190, 380)
animation = Rect(10, 10, 580, 380)
# Clock for FPS of the game
Clock = time.Clock()
#This represents what frame that the game is on
frameNumber = 0
#Open database file, retrieve the data, and get text from diologue at the frame
with open("data.json", "r") as data:
    database = json.load(data)
text = database[f"{frameNumber}"]["diologue"]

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
