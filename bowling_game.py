class BowlingGame:
    def __init__(self):
        self.rolls = []

    def roll(self, pins: int):
        self.rolls.append(pins)

    def score(self) -> int:
        score = 0
        roll_index = 0
        for _ in range(10):
            if self.rolls[roll_index] == 10:  # strike
                score += 10 + self.rolls[roll_index + 1] + self.rolls[roll_index + 2]
                roll_index += 1
            elif self.rolls[roll_index] + self.rolls[roll_index + 1] == 10:  # spare
                score += 10 + self.rolls[roll_index + 2]
                roll_index += 2
            else:  # open
                score += self.rolls[roll_index] + self.rolls[roll_index + 1]
                roll_index += 2
        return score

def example_game() -> BowlingGame:
    g = BowlingGame()
    g.roll(10)                # F1
    g.roll(3); g.roll(6)      # F2
    g.roll(5); g.roll(5)      # F3 spare
    g.roll(8); g.roll(1)      # F4
    g.roll(10); g.roll(10); g.roll(10)  # F5–F7 strikes
    g.roll(9); g.roll(0)      # F8
    g.roll(7); g.roll(3)      # F9 spare
    g.roll(10); g.roll(10); g.roll(8)   # F10 with bonuses
    return g
