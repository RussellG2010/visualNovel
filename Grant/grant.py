import pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Grant")
running = True
diologue = pygame.Rect(10, 400, 780, 190)
def draw(Rect):
    pygame.draw.rect(screen, (0, 0, 0), Rect)
def draw_text_given_rect_loop_at_edge_of_rect(text, color, surface, rect, fontsizeinpixelwidth=36):
    font = pygame.font.Font(None, fontsizeinpixelwidth)
    textobjrow1 = font.render(text[0:rect.width//fontsizeinpixelwidth * 2], 1, color)
    print()
    textrect = textobjrow1.get_rect()
    textrect.topleft = rect.topleft
    surface.blit(textobjrow1, textrect)
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((255, 255, 255))
    draw(diologue)
    draw_text_given_rect_loop_at_edge_of_rect("Hello, World! I am Grant.", (255, 255, 255), screen, diologue)
    pygame.display.flip()