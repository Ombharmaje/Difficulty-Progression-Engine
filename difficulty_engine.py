class DifficultyEngine:

    def __init__(self):
        self.levels = ["easy", "medium", "hard"]

    def get_next_difficulty(
        self,
        current_level,
        correct_streak,
        wrong_streak
    ):

        current_index = self.levels.index(current_level)

        # Increase difficulty
        if correct_streak >= 2:
            if current_index < len(self.levels) - 1:
                return self.levels[current_index + 1]

        # Reduce difficulty (fallback)
        if wrong_streak >= 2:
            if current_index > 0:
                return self.levels[current_index - 1]

        # Stay same
        return current_level