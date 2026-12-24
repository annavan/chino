import pygame
import math

from ui.components import (
    GOLD, LIGHT_GOLD, CREAM, BLACK,
    RED, DARK_RED, NEON_YELLOW,
    draw_text, draw_button
)


GREEN = (13, 75, 49)
DARK_GREEN = (7, 48, 34)
LIGHT_GREEN = (23, 103, 66)
CARD_WHITE = (250, 246, 230)
CARD_RED = (190, 35, 48)
CARD_BLACK = (25, 25, 29)


class BlackjackScreen:
    def __init__(self):
        self.title_font = pygame.font.SysFont(
            "georgia", 19, bold=True
        )
        self.label_font = pygame.font.SysFont(
            "arial", 10, bold=True
        )
        self.card_font = pygame.font.SysFont(
            "georgia", 20, bold=True
        )
        self.card_suit_font = pygame.font.SysFont(
            "arial", 22, bold=True
        )
        self.button_font = pygame.font.SysFont(
            "arial", 12, bold=True
        )
        self.small_font = pygame.font.SysFont(
            "arial", 9, bold=True
        )

        self.back_button = pygame.Rect(12, 10, 58, 25)

        self.bet_buttons = [
            (pygame.Rect(12, 258, 40, 40), 10),
            (pygame.Rect(60, 258, 40, 40), 20),
            (pygame.Rect(108, 258, 40, 40), 50),
            (pygame.Rect(156, 258, 40, 40), 100),
        ]

        self.hit_button = pygame.Rect(263, 265, 62, 28)
        self.stand_button = pygame.Rect(332, 265, 62, 28)
        self.new_button = pygame.Rect(401, 265, 67, 28)

        self.selected_bet = 25

        self.animation_active = False
        self.animation_start = 0
        self.animation_duration = 250
        self.animation_card_index = 0

        self.dealer_animation_active = False
        self.dealer_animation_phase = "IDLE"
        self.dealer_animation_start = 0
        self.dealer_animation_delay = 900
        self.dealer_card_delay = 850

        self.result_start = 0
        self.result_animation_active = False
        self.last_result = None
        self.last_balance = 0

    def draw_card(self, screen, card, x, y):
        rect = pygame.Rect(x, y, 42, 58)

        pygame.draw.rect(
            screen, CARD_WHITE, rect,
            border_radius=5
        )
        pygame.draw.rect(
            screen, GOLD, rect,
            width=2, border_radius=5
        )

        if card.suit in ("♥", "♦"):
            color = CARD_RED
        else:
            color = CARD_BLACK

        draw_text(
            screen, card.rank, self.card_font,
            color, x + 12, y + 14
        )

        draw_text(
            screen, card.suit, self.card_suit_font,
            color, x + 28, y + 42
        )

    def draw_card_back(self, screen, x, y):
        rect = pygame.Rect(x, y, 42, 58)

        pygame.draw.rect(
            screen, DARK_RED, rect,
            border_radius=5
        )
        pygame.draw.rect(
            screen, GOLD, rect,
            width=2, border_radius=5
        )

        inner = rect.inflate(-7, -7)
        pygame.draw.rect(
            screen, RED, inner,
            width=1, border_radius=3
        )

        draw_text(
            screen, "C", self.title_font,
            LIGHT_GOLD, x + 21, y + 29
        )

    def draw_hand(self, screen, hand, start_x, y):
        for i, card in enumerate(hand.cards):
            self.draw_card(
                screen, card,
                start_x + i * 49, y
            )

    def draw(self, screen, game, balance):
        screen.fill(DARK_GREEN)

        # green felt table
        pygame.draw.rect(
            screen, GREEN,
            (5, 5, 470, 310),
            border_radius=18
        )

        # decorative gold table border
        pygame.draw.rect(
            screen, GOLD,
            (5, 5, 470, 310),
            width=3, border_radius=18
        )

        pygame.draw.rect(
            screen, LIGHT_GOLD,
            (11, 11, 458, 298),
            width=1, border_radius=15
        )

        # top bar
        draw_button(
            screen, self.back_button,
            "BACK", self.small_font
        )

        draw_text(
            screen, "BLACKJACK",
            self.title_font, GOLD, 240, 23
        )

        draw_text(
            screen, f"{balance:,} CHIPS",
            self.label_font, CREAM, 405, 23
        )

        # dealer area
        draw_text(
            screen, "DEALER",
            self.label_font, LIGHT_GOLD, 240, 55
        )

        if game.status == "READY":
            self.draw_card_back(screen, 194, 65)
            self.draw_card_back(screen, 243, 65)

        elif self.animation_active and game.status == "PLAYING":
            self.draw_animated_card(
                screen, game.player.cards[0], 194, 178, 0
            )
            self.draw_animated_card(
                screen, game.dealer.cards[0], 194, 65, 1
            )
            self.draw_animated_card(
                screen, game.player.cards[1], 243, 178, 2
            )
            self.draw_animated_card(
                screen, game.dealer.cards[1], 243, 65, 3,
                face_down=True
            )

        elif game.status == "PLAYING":
            self.draw_card(screen, game.dealer.cards[0], 194, 65)
            self.draw_card_back(screen, 243, 65)

        else:
            self.draw_hand(screen, game.dealer, 194, 65)

            draw_text(
                screen, str(game.dealer.value),
                self.label_font, CREAM, 240, 130
            )

        # middle divider
        pygame.draw.line(
            screen, GOLD,
            (35, 150), (445, 150), 1
        )

        # player area
        draw_text(
            screen, "YOUR HAND",
            self.label_font, LIGHT_GOLD, 240, 168
        )

        if game.status == "READY":
            self.draw_card_back(screen, 194, 178)
            self.draw_card_back(screen, 243, 178)

        elif self.animation_active and game.status == "PLAYING":
            pass  # cards are drawn by the animation above

        else:
            self.draw_hand(screen, game.player, 194, 178)
            draw_text(
                screen, str(game.player.value),
                self.label_font, CREAM, 240, 241
            )

        # status / bet information
        if game.status == "READY":
            message = "SELECT YOUR BET"
        else:
            message = game.message

        if game.status == "FINISHED":
            self.draw_result_panel(screen, game.message)
        else:
            draw_text(
                screen, message,
                self.label_font, NEON_YELLOW, 240, 252
            )

        # bet and action buttons
        for rect, amount in self.bet_buttons:
            self.draw_bet_chip(
                screen, rect, amount,
                amount == self.selected_bet
            )

        if game.status == "PLAYING":
            draw_button(
                screen, self.hit_button,
                "HIT", self.button_font,
                color=RED
            )
            draw_button(
                screen, self.stand_button,
                "STAND", self.button_font,
                color=DARK_RED
            )
        else:
            draw_button(
                screen, self.new_button,
                "DEAL", self.button_font,
                color=RED
            )

        if game.status == "FINISHED":
            self.draw_result_animation(screen)

    def handle_click(self, position, game):
        if self.back_button.collidepoint(position):
            return "BACK"

        if game.status == "READY":
            for rect, amount in self.bet_buttons:
                if rect.collidepoint(position):
                    self.selected_bet = amount
                    return ("BET", amount)

            if self.new_button.collidepoint(position):
                return ("DEAL", self.selected_bet)

        elif game.status == "PLAYING":
            if self.hit_button.collidepoint(position):
                return "HIT"

            if self.stand_button.collidepoint(position):
                return "STAND"

        elif game.status == "FINISHED":
            if self.new_button.collidepoint(position):
                return ("DEAL", self.selected_bet)

        return None

    def start_deal_animation(self):
        self.animation_active = True
        self.animation_start = pygame.time.get_ticks()

    def draw_animated_card(self, screen, card, x, y, index,
                           face_down=False):
        delay = index * 180
        elapsed = pygame.time.get_ticks() - self.animation_start - delay

        if elapsed < 0:
            return

        progress = min(elapsed / self.animation_duration, 1)
        progress = 1 - (1 - progress) ** 3

        start_x, start_y = 430, 65
        current_x = int(start_x + (x - start_x) * progress)
        current_y = int(start_y + (y - start_y) * progress)

        if face_down:
            self.draw_card_back(screen, current_x, current_y)
        else:
            self.draw_card(screen, card, current_x, current_y)

        if index == 3 and progress >= 1:
            self.animation_active = False

    def start_dealer_animation(self):
        self.dealer_animation_active = True
        self.dealer_animation_phase = "REVEAL"
        self.dealer_animation_start = pygame.time.get_ticks()

    def update(self, game):
        if not self.dealer_animation_active:
            return

        now = pygame.time.get_ticks()
        elapsed = now - self.dealer_animation_start

        # Phase 1: Reveal the dealer's hidden card
        if self.dealer_animation_phase == "REVEAL":
            if elapsed >= self.dealer_animation_delay:
                self.dealer_animation_phase = "DRAW"
                self.dealer_animation_start = now

        # Phase 2: Dealer draws one card at a time
        elif self.dealer_animation_phase == "DRAW":
            if elapsed >= self.dealer_card_delay:
                result = game.dealer_step()
                self.dealer_animation_start = now

                if result == "FINISHED":
                    self.dealer_animation_phase = "RESULT"
                elif result == "INVALID":
                    self.dealer_animation_phase = "RESULT"

        # Phase 3: Show the result
        elif self.dealer_animation_phase == "RESULT":
            if elapsed >= 700:
                self.dealer_animation_active = False
                self.dealer_animation_phase = "IDLE"

    def start_result_animation(self, game, balance):
        self.result_animation_active = True
        self.result_start = pygame.time.get_ticks()
        self.last_result = game.message
        self.last_balance = balance

    def draw_result_panel(self, screen, result):
        colors = {
            "YOU WIN": NEON_YELLOW,
            "BLACKJACK": LIGHT_GOLD,
            "DEALER WINS": (235, 95, 95),
            "DEALER BLACKJACK": (235, 95, 95),
            "BUST": (235, 95, 95),
            "PUSH": CREAM,
        }

        color = colors.get(result, CREAM)

        panel = pygame.Rect(105, 137, 270, 34)

        pygame.draw.rect(
            screen, DARK_RED, panel,
            border_radius=6
        )

        pygame.draw.rect(
            screen, GOLD, panel,
            width=2, border_radius=6
        )

        font = pygame.font.SysFont(
            "georgia", 18, bold=True
        )

        draw_text(
            screen, result,
            font, color,
            panel.centerx, panel.centery
        )

    def draw_bet_chip(self, screen, rect, amount, selected):
        colors = {
            10: (45, 105, 180),
            20: (185, 40, 48),
            50: (35, 125, 75),
            100: (35, 35, 42),
        }

        color = colors[amount]

        center = rect.center
        radius = 19

        # Outer chip
        pygame.draw.circle(screen, GOLD, center, radius)
        pygame.draw.circle(screen, color, center, radius - 2)

        # Decorative inner ring
        pygame.draw.circle(
            screen, CREAM, center, radius - 6, 2
        )

        # Small decorative marks
        for angle in range(0, 360, 45):
            import math

            start_x = center[0] + int(
                13 * math.cos(math.radians(angle))
            )
            start_y = center[1] + int(
                13 * math.sin(math.radians(angle))
            )

            end_x = center[0] + int(
                17 * math.cos(math.radians(angle))
            )
            end_y = center[1] + int(
                17 * math.sin(math.radians(angle))
            )

            pygame.draw.line(
                screen, CREAM,
                (start_x, start_y),
                (end_x, end_y), 2
            )

        # Denomination
        draw_text(
            screen, str(amount),
            self.small_font, CREAM,
            center[0], center[1]
        )

        # Highlight selected chip
        if selected:
            pygame.draw.circle(
                screen, NEON_YELLOW, center,
                radius + 3, 2
            )