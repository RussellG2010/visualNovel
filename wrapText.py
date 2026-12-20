import pygame

def draw_text(screen, text, rect, color=(255, 255, 255), font_size=30):
    padding = 5
    width = rect.width - padding * 2
    height = rect.height - padding * 2

    if width <= 0 or height <= 0:
        return

    for size in range(font_size, 0, -1):
        font = pygame.font.Font(None, size)
        lines = []
        line = ""

        for word in text.split():
            test_line = line + " " + word if line else word

            if font.size(test_line)[0] <= width:
                line = test_line
            else:
                if line:
                    lines.append(line)
                line = word

        if line:
            lines.append(line)

        line_height = font.get_linesize()

        # Check both width and height
        if (all(font.size(l)[0] <= width for l in lines)
                and len(lines) * line_height <= height):
            break
    else:
        return  # Text cannot fit, even at size 1

    y = rect.y + padding

    for line in lines:
        surface = font.render(line, True, color)
        screen.blit(surface, (rect.x + padding, y))
        y += line_height