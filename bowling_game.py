class BowlingGame:
    def __init__(self):
        self.rolls = []

    def roll(self, pins: int):
        if pins < 0 or pins > 10:
            raise ValueError("Pins must be between 0 and 10")
        if self.is_game_over():
            raise RuntimeError("Cannot roll after game is complete")
        self.rolls.append(pins)
        if not self._valid_rolls():
            raise ValueError("Invalid frame: total pins exceed 10")

    def score(self) -> int:
        score = 0
        roll_index = 0
        for frame in range(10):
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

    def is_game_over(self) -> bool:
        roll_index = 0
        for frame in range(9):
            if roll_index >= len(self.rolls):
                return False
            if self.rolls[roll_index] == 10:
                roll_index += 1
            else:
                if roll_index + 1 >= len(self.rolls):
                    return False
                roll_index += 2

        if roll_index >= len(self.rolls):
            return False

        first = self.rolls[roll_index]
        if first == 10:  # strike in 10th frame
            return len(self.rolls) >= roll_index + 3
        elif roll_index + 1 < len(self.rolls):
            second = self.rolls[roll_index + 1]
            if first + second == 10:  # spare in 10th frame
                return len(self.rolls) >= roll_index + 3
            else:  # open frame
                return len(self.rolls) >= roll_index + 2
        return False

    def _valid_rolls(self) -> bool:
        roll_index = 0
        for frame in range(9):
            if roll_index >= len(self.rolls):
                return True
            if self.rolls[roll_index] == 10:
                roll_index += 1
            else:
                if roll_index + 1 < len(self.rolls):
                    if self.rolls[roll_index] + self.rolls[roll_index + 1] > 10:
                        return False
                roll_index += 2
        return True
