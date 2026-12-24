
import pygame
import math

# vintage vegas meets retro arcade

BLACK = (13, 8, 12)
DARK_RED = (64, 9, 20)
RED = (155, 22, 40)
GOLD = (218, 169, 55)
LIGHT_GOLD = (255, 220, 125)
CREAM = (255, 239, 205)
WHITE = (255, 255, 255)
GRAY = (130, 115, 110)

NEON_PINK = (255, 48, 125)
NEON_BLUE = (50, 195, 255)
NEON_YELLOW = (255, 225, 75)

WIDTH = 480
HEIGHT = 320


def draw_text(surface, text, font, color, x, y, center=True):

    rendered = font.render(str(text), True, color)
    rect = rendered.get_rect()

    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)

    surface.blit(rendered, rect)


def draw_button(surface, rect, text, font,
                color=DARK_RED, border_color=GOLD):

    # main button
    pygame.draw.rect(
        surface, color, rect,
        border_radius=6
    )

    # outer gold border
    pygame.draw.rect(
        surface, border_color, rect,
        width=2, border_radius=6
    )

    # inner highlight
    inner = rect.inflate(-6, -6)

    pygame.draw.rect(
        surface, RED, inner,
        width=1, border_radius=4
    )

    # button text
    draw_text(
        surface, text, font, CREAM,
        rect.centerx, rect.centery
    )


def draw_marquee(surface, rect, color=GOLD):

    pygame.draw.rect(
        surface, DARK_RED, rect,
        border_radius=12
    )

    pygame.draw.rect(
        surface, color, rect,
        width=2, border_radius=12
    )

    # decorative illuminated bulbs
    for x in range(rect.left + 12, rect.right - 5, 15):

        for y in [rect.top + 7, rect.bottom - 7]:

            pygame.draw.circle(
                surface, NEON_YELLOW, (x, y), 2
            )


def draw_chip(surface, x, y, radius, color):

    pygame.draw.circle(
        surface, color, (x, y), radius
    )

    pygame.draw.circle(
        surface, GOLD, (x, y), radius,
        width=2
    )

    pygame.draw.circle(
        surface, CREAM, (x, y), radius - 5,
        width=1
    )

    # chip markings
    for angle in range(0, 360, 90):

        import math

        px = x + int((radius - 4) * math.cos(
            math.radians(angle)
        ))

        py = y + int((radius - 4) * math.sin(
            math.radians(angle)
        ))

        pygame.draw.circle(
            surface, CREAM, (px, py), 2
        )

def draw_animated_marquee(surface, rect, frame):

    pygame.draw.rect(
        surface, DARK_RED, rect,
        border_radius=12
    )

    pygame.draw.rect(
        surface, GOLD, rect,
        width=2, border_radius=12
    )

    # alternating illuminated bulbs
    colors = [NEON_YELLOW, NEON_PINK, NEON_BLUE]

    for i, x in enumerate(range(rect.left + 12, rect.right - 5, 15)):

        color_index = (i + frame // 8) % len(colors)
        color = colors[color_index]

        for y in [rect.top + 7, rect.bottom - 7]:

            pygame.draw.circle(surface, color, (x, y), 3)
            pygame.draw.circle(surface, CREAM, (x, y), 1)


def draw_neon_button(surface, rect, text, font, frame):

    # pulsing neon border
    pulse = abs(math.sin(frame * 0.06))

    border_color = (
        255,
        int(80 + pulse * 100),
        int(100 + pulse * 155)
    )

    pygame.draw.rect(
        surface, DARK_RED, rect,
        border_radius=6
    )

    pygame.draw.rect(
        surface, border_color, rect,
        width=2, border_radius=6
    )

    draw_text(
        surface, text, font, CREAM,
        rect.centerx, rect.centery
    )