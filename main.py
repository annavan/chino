
import pygame
import sys

from ui.home_screen import HomeScreen
from core.navigation import Navigation
from core.wallet import Wallet
from games.blackjack import BlackjackGame
from ui.blackjack_screen import BlackjackScreen

from ui.components import (
    WIDTH, HEIGHT, BLACK, GOLD,
    LIGHT_GOLD, CREAM,
    draw_text, draw_button
)


pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("CHINO - Las Vegas Casino")

clock = pygame.time.Clock()
frame = 0

title_font = pygame.font.SysFont("georgia", 30, bold=True)
normal_font = pygame.font.SysFont("georgia", 17)
small_font = pygame.font.SysFont("arial", 13)

home = HomeScreen()
navigation = Navigation()

wallet = Wallet(starting_balance=1000)

blackjack_game = BlackjackGame(wallet)
blackjack_screen = BlackjackScreen()

back_button = pygame.Rect(15, 15, 85, 32)


def draw_game_screen():
    screen.fill(BLACK)

    pygame.draw.rect(
        screen, GOLD,
        (5, 5, 470, 310),
        width=2, border_radius=8
    )

    draw_button(
        screen, back_button,
        "BACK", small_font
    )

    game = navigation.selected_game

    draw_text(
        screen, game,
        title_font, GOLD, 240, 105
    )

    draw_text(
        screen, "COMING SOON",
        normal_font, CREAM, 240, 155
    )

    draw_text(
        screen, "Your casino experience starts here.",
        small_font, LIGHT_GOLD, 240, 190
    )

    draw_text(
        screen, f"AVAILABLE CHIPS: {wallet.balance:,}",
        small_font, GOLD, 240, 245
    )


def draw_wallet_screen():
    screen.fill(BLACK)

    pygame.draw.rect(
        screen, GOLD,
        (5, 5, 470, 310),
        width=2, border_radius=8
    )

    draw_button(
        screen, back_button,
        "BACK", small_font
    )

    draw_text(
        screen, "MY WALLET",
        title_font, GOLD, 240, 95
    )

    draw_text(
        screen, f"{wallet.balance:,}",
        title_font, CREAM, 240, 155
    )

    draw_text(
        screen, "CHINO CHIPS",
        normal_font, LIGHT_GOLD, 240, 195
    )


running = True

try:
    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if navigation.current_screen != "HOME":
                        navigation.go_home()
                    else:
                        running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    position = event.pos

                    if navigation.current_screen == "HOME":
                        selection = home.handle_click(position)

                        if selection == "WALLET":
                            navigation.open_wallet()

                        elif selection:
                            navigation.open_game(selection)

                    elif (
                        navigation.current_screen == "GAME"
                        and navigation.selected_game == "BLACKJACK"
                    ):
                        if (
                            blackjack_screen.animation_active
                            or blackjack_screen.dealer_animation_active
                        ):
                            continue

                        action = blackjack_screen.handle_click(
                            position, blackjack_game
                        )

                        if action == "BACK":
                            navigation.go_home()

                        elif action == "HIT":
                            blackjack_game.hit()

                        elif action == "STAND":
                            blackjack_game.stand()

                            if blackjack_game.status == "DEALER TURN":
                                blackjack_screen.start_dealer_animation()

                        elif isinstance(action, tuple):
                            action_type, amount = action

                            if action_type == "DEAL":
                                if blackjack_game.start_round(amount):
                                    if blackjack_game.status == "PLAYING":
                                        blackjack_screen.start_deal_animation()
                                else:
                                    blackjack_game.message = "NOT ENOUGH CHIPS"

                    else:
                        if back_button.collidepoint(position):
                            navigation.go_home()

        if navigation.current_screen == "HOME":
            home.draw(screen, wallet.balance, frame)

        elif navigation.current_screen == "GAME":
            if navigation.selected_game == "BLACKJACK":
                blackjack_screen.update(blackjack_game)

                blackjack_screen.draw(
                    screen, blackjack_game, wallet.balance
                )
            else:
                draw_game_screen()

        elif navigation.current_screen == "WALLET":
            draw_wallet_screen()

        pygame.display.flip()

        frame += 1
        clock.tick(60)

finally:
    wallet.close()
    pygame.quit()

sys.exit()