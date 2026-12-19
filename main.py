import pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
Clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((255, 255, 255))
    pygame.display.flip()
    Clock.tick(15)
pygame.quit()