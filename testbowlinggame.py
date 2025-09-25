import unittest
from bowling_game import BowlingGame  # assuming the backend class is named BowlingGame


class TestBowlingGame(unittest.TestCase):

    def setUp(self):
        self.game = BowlingGame()

    def roll_many(self, rolls, pins):
        """Helper to roll the same value multiple times."""
        for _ in range(rolls):
            self.game.roll(pins)

    def roll_sequence(self, rolls):
        """Helper to roll a specific sequence of values."""
        for pins in rolls:
            self.game.roll(pins)

    # --- Core test cases ---

    def test_gutter_game(self):
        self.roll_many(20, 0)
        self.assertEqual(self.game.score(), 0)

    def test_all_ones(self):
        self.roll_many(20, 1)
        self.assertEqual(self.game.score(), 20)

    def test_single_spare(self):
        self.roll_sequence([5, 5, 3] + [0] * 17)
        self.assertEqual(self.game.score(), 16)

    def test_single_strike(self):
        self.roll_sequence([10, 3, 6] + [0] * 16)
        self.assertEqual(self.game.score(), 28)

    def test_two_consecutive_strikes(self):
        self.roll_sequence([10, 10, 4, 2] + [0] * 14)
        self.assertEqual(self.game.score(), 46)

    def test_perfect_game(self):
        self.roll_many(12, 10)
        self.assertEqual(self.game.score(), 300)

    def test_all_spares(self):
        self.roll_many(21, 5)
        self.assertEqual(self.game.score(), 150)

    def test_10th_frame_spare_with_bonus(self):
        self.roll_sequence([0] * 18 + [9, 1, 7])
        self.assertEqual(self.game.score(), 17)

    def test_10th_frame_strike_with_bonus(self):
        self.roll_sequence([0] * 18 + [10, 10, 10])
        self.assertEqual(self.game.score(), 30)

    # --- Negative cases ---

    def test_invalid_negative_roll(self):
        with self.assertRaises(ValueError):
            self.game.roll(-1)

    def test_invalid_roll_more_than_10(self):
        with self.assertRaises(ValueError):
            self.game.roll(11)

    def test_invalid_frame_total_more_than_10(self):
        self.game.roll(5)
        with self.assertRaises(ValueError):
            self.game.roll(6)

    def test_roll_after_game_complete(self):
        self.roll_many(20, 0)
        with self.assertRaises(RuntimeError):
            self.game.roll(1)


if __name__ == "__main__":
    unittest.main()
