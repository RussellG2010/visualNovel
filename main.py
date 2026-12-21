from pygame import display, Rect, time, init, QUIT, quit, MOUSEBUTTONDOWN, image, transform
from pygame import event as events
from drawing import drawRects, getRects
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

text = database[str(frameNumber)]["diologue"]
buttons = database[str(frameNumber)]["buttons"]
squares = getRects(len(buttons))
frameRate = database[str(frameNumber)]["animation"][1]

animationFrame = 0
animationMaxFrame = len(database[str(frameNumber)]["animation"][0]) - 1
running = True
while running:
    # gets all of the player events
    for event in events.get():
        if event.type == QUIT:
            running = False
        if event.type == MOUSEBUTTONDOWN and event.button == 1:
            for (reference, _), square in zip(buttons, squares):
                if square.collidepoint(event.pos):
                    frameNumber = int(reference)
                    text = database[str(frameNumber)]["diologue"]
                    buttons = database[str(frameNumber)]["buttons"]
                    squares = getRects(len(buttons))
                    animationFrame = 0
                    animationMaxFrame = len(database[str(frameNumber)]["animation"][0]) - 1
                    frameRate = database[str(frameNumber)]["animation"][1]
                    break
    # Resets screen
    screen.fill((30, 30, 30))

    # Draws Main boxes for all functions
    drawRects(screen, [diologue, choices, animation])

    #Draw animation frames on the animation square
    if database[str(frameNumber)]["animation"][0]:
        animationImage = transform.scale(image.load(f"Animations/{database[str(frameNumber)]["animation"][0][animationFrame]}").convert_alpha(), (animation.width - 20, animation.height - 20))
        screen.blit(animationImage, (animation.topleft[0] + 10, animation.topleft[1] + 10))
    # Progress animation frames.
    if animationFrame < animationMaxFrame:
        animationFrame += 1
    else:
        animationFrame = 0

    # Draws diologue text
    draw_text(screen, text, diologue)

    # Draw option rects
    drawRects(screen, squares, (50, 50, 50))

    #draws text corresponding to the second part of the list and aligning buttons and squares together to the same one.
    for (_, desision), square in zip(buttons, squares):
        draw_text(screen, desision, square)

    # Actually set the frame to everything changed
    display.flip()

    # Sets the frame rate
    Clock.tick(frameRate)

quit()
