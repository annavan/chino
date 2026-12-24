
import pygame
from ui.components import draw_animated_marquee
from ui.components import draw_neon_button

from ui.components import (
    BLACK, DARK_RED, RED, GOLD,
    LIGHT_GOLD, CREAM, NEON_PINK,
    NEON_BLUE, NEON_YELLOW,
    draw_text, draw_button, draw_marquee,
    draw_chip
)


class HomeScreen:

    def __init__(self):

        self.title_font = pygame.font.SysFont(
            "georgia", 39, bold=True
        )

        self.subtitle_font = pygame.font.SysFont(
            "georgia", 11, italic=True
        )

        self.button_font = pygame.font.SysFont(
            "georgia", 14, bold=True
        )

        self.small_font = pygame.font.SysFont(
            "arial", 10, bold=True
        )

        self.games = [
            "BLACKJACK",
            "SLOTS",
            "POKER",
            "ROULETTE",
            "VIDEO POKER",
            "CRAPS",
            "BACCARAT"
        ]

        self.buttons = []

        for i, game in enumerate(self.games):

            col = i % 2
            row = i // 2

            x = 27 + col * 218
            y = 121 + row * 43

            rect = pygame.Rect(x, y, 190, 34)

            self.buttons.append((rect, game))

        self.wallet_button = pygame.Rect(
            345, 84, 112, 27
        )

    def draw(self, screen, balance, frame):

        screen.fill(BLACK)

        # background decorative casino stripes
        for y in range(0, 320, 8):

            pygame.draw.line(
                screen,
                (23, 11, 17),
                (0, y),
                (480, y),
                1
            )

        # outer casino marquee
        draw_animated_marquee(
            screen,
            pygame.Rect(5, 5, 470, 310),
            frame
        )

        # decorative chips
        draw_chip(screen, 28, 43, 13, RED)
        draw_chip(screen, 452, 43, 13, NEON_BLUE)

        # casino logo
        draw_text(
            screen,
            "CHINO",
            self.title_font,
            GOLD,
            240, 34
        )

        # neon style accent lines
        pygame.draw.line(
            screen, NEON_PINK,
            (152, 60), (328, 60), 1
        )

        draw_text(
            screen,
            "★  LAS VEGAS CASINO  ★",
            self.subtitle_font,
            LIGHT_GOLD,
            240, 72
        )

        # wallet display
        draw_button(
            screen,
            self.wallet_button,
            f"{balance:,} CHIPS",
            self.small_font,
            color=DARK_RED,
            border_color=NEON_YELLOW
        )

        # menu heading
        draw_text(
            screen,
            "SELECT YOUR GAME",
            self.small_font,
            CREAM,
            240, 109
        )

        # game selection buttons
        for i, (rect, game) in enumerate(self.buttons):
            draw_neon_button(
                screen,
                rect,
                game,
                self.button_font,
                frame + i * 10
            )

        # footer
        draw_text(
            screen,
            "GOOD LUCK  •  HAVE FUN",
            self.small_font,
            GOLD,
            240, 299
        )

    def handle_click(self, position):

        for rect, game in self.buttons:

            if rect.collidepoint(position):
                return game

        if self.wallet_button.collidepoint(position):
            return "WALLET"

        return None