
import unittest

from games.blackjack import Card, Hand


class TestBlackjack(unittest.TestCase):

    def test_number_cards(self):
        hand = Hand()
        hand.add_card(Card("7", "♠"))
        hand.add_card(Card("8", "♥"))
        self.assertEqual(hand.value, 15)

    def test_face_cards(self):
        hand = Hand()
        hand.add_card(Card("K", "♠"))
        hand.add_card(Card("Q", "♥"))
        self.assertEqual(hand.value, 20)

    def test_ace_as_eleven(self):
        hand = Hand()
        hand.add_card(Card("A", "♠"))
        hand.add_card(Card("7", "♥"))
        self.assertEqual(hand.value, 18)

    def test_ace_changes_to_one(self):
        hand = Hand()
        hand.add_card(Card("A", "♠"))
        hand.add_card(Card("9", "♥"))
        hand.add_card(Card("8", "♦"))
        self.assertEqual(hand.value, 18)

    def test_two_aces(self):
        hand = Hand()
        hand.add_card(Card("A", "♠"))
        hand.add_card(Card("A", "♥"))
        self.assertEqual(hand.value, 12)

    def test_blackjack(self):
        hand = Hand()
        hand.add_card(Card("A", "♠"))
        hand.add_card(Card("K", "♥"))
        self.assertTrue(hand.is_blackjack)

    def test_bust(self):
        hand = Hand()
        hand.add_card(Card("K", "♠"))
        hand.add_card(Card("8", "♥"))
        hand.add_card(Card("7", "♦"))
        self.assertTrue(hand.is_busted)


if __name__ == "__main__":
    unittest.main()