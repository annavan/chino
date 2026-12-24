
import random
from dataclasses import dataclass


SUITS = ["♠", "♥", "♦", "♣"]
RANKS = [
    "2", "3", "4", "5", "6", "7", "8", "9",
    "10", "J", "Q", "K", "A"
]


@dataclass
class Card:
    rank: str
    suit: str

    @property
    def value(self):
        if self.rank in ("J", "Q", "K"):
            return 10
        if self.rank == "A":
            return 11
        return int(self.rank)

    def __str__(self):
        return f"{self.rank}{self.suit}"


class Hand:
    def __init__(self):
        self.cards = []

    def add_card(self, card):
        self.cards.append(card)

    @property
    def value(self):
        total = sum(card.value for card in self.cards)
        aces = sum(1 for card in self.cards if card.rank == "A")

        while total > 21 and aces:
            total -= 10
            aces -= 1

        return total

    @property
    def is_blackjack(self):
        return len(self.cards) == 2 and self.value == 21

    @property
    def is_busted(self):
        return self.value > 21

    def __str__(self):
        return " ".join(str(card) for card in self.cards)

class BlackjackGame:
    def __init__(self, wallet):
        self.wallet = wallet
        self.deck = []
        self.player = Hand()
        self.dealer = Hand()
        self.bet = 0
        self.status = "READY"
        self.message = "PLACE YOUR BET"

    def create_deck(self):
        self.deck = [
            Card(rank, suit)
            for suit in SUITS
            for rank in RANKS
        ]
        random.shuffle(self.deck)

    def draw_card(self):
        if not self.deck:
            self.create_deck()
        return self.deck.pop()

    def start_round(self, bet):
        if self.status in ("PLAYING", "DEALER TURN"):
            return False

        if bet <= 0 or bet > self.wallet.balance:
            return False

        if not self.wallet.place_bet(bet):
            return False

        self.bet = bet
        self.player = Hand()
        self.dealer = Hand()
        self.create_deck()

        self.player.add_card(self.draw_card())
        self.dealer.add_card(self.draw_card())
        self.player.add_card(self.draw_card())
        self.dealer.add_card(self.draw_card())

        self.status = "PLAYING"
        self.message = "YOUR TURN"

        self.check_naturals()
        return True

    def check_naturals(self):
        player_bj = self.player.is_blackjack
        dealer_bj = self.dealer.is_blackjack

        if player_bj and dealer_bj:
            self.finish_round("PUSH", self.bet)
        elif player_bj:
            self.finish_round("BLACKJACK", self.bet * 2.5)
        elif dealer_bj:
            self.finish_round("DEALER BLACKJACK", 0)

    def hit(self):
        if self.status != "PLAYING":
            return

        self.player.add_card(self.draw_card())

        if self.player.is_busted:
            self.finish_round("BUST", 0)
        else:
            self.message = "HIT OR STAND?"

    def stand(self):
        if self.status != "PLAYING":
            return

        # Reveal the dealer's hidden card.
        self.status = "DEALER TURN"
        self.message = "DEALER'S TURN"

    def dealer_step(self):
        """Advance the dealer's turn by one card."""
        if self.status != "DEALER TURN":
            return "INVALID"

        if self.dealer.value < 17:
            self.dealer.add_card(self.draw_card())

            if self.dealer.is_busted:
                self.resolve_round()
                return "FINISHED"

            if self.dealer.value < 17:
                return "CARD"

        self.resolve_round()
        return "FINISHED"

    def resolve_round(self):
        player_total = self.player.value
        dealer_total = self.dealer.value

        if self.dealer.is_busted:
            self.finish_round("YOU WIN", self.bet * 2)
        elif player_total > dealer_total:
            self.finish_round("YOU WIN", self.bet * 2)
        elif player_total < dealer_total:
            self.finish_round("DEALER WINS", 0)
        else:
            self.finish_round("PUSH", self.bet)

    def finish_round(self, result, payout):
        self.status = "FINISHED"
        self.message = result

        if payout:
            self.wallet.payout(int(payout))

    def reset(self):
        self.player = Hand()
        self.dealer = Hand()
        self.bet = 0
        self.status = "READY"
        self.message = "PLACE YOUR BET"