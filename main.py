import pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
Clock = pygame.time.Clock()

diologue = pygame.Rect(10, 400, 780, 190)
choices = pygame.Rect(600, 10, 190, 380)
animation = pygame.Rect(10, 10, 580, 380)

def draw(Rect):
    pygame.draw.rect(screen, (0, 0, 0), Rect)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((30, 30, 30))
    draw(diologue)
    draw(choices)
    draw(animation)
    pygame.display.flip()
    Clock.tick(15)
pygame.quit()