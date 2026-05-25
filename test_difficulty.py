from difficulty_engine import DifficultyEngine

engine = DifficultyEngine()


def test_easy_to_medium():

    result = engine.get_next_difficulty(
        "easy",
        correct_streak=2,
        wrong_streak=0
    )

    assert result == "medium"


def test_medium_to_hard():

    result = engine.get_next_difficulty(
        "medium",
        correct_streak=2,
        wrong_streak=0
    )

    assert result == "hard"


def test_hard_to_medium():

    result = engine.get_next_difficulty(
        "hard",
        correct_streak=0,
        wrong_streak=2
    )

    assert result == "medium"


def test_medium_to_easy():

    result = engine.get_next_difficulty(
        "medium",
        correct_streak=0,
        wrong_streak=2
    )

    assert result == "easy"


def test_no_sudden_jump():

    result = engine.get_next_difficulty(
        "easy",
        correct_streak=5,
        wrong_streak=0
    )

    assert result == "medium"


def test_same_level():

    result = engine.get_next_difficulty(
        "medium",
        correct_streak=1,
        wrong_streak=1
    )

    assert result == "medium"