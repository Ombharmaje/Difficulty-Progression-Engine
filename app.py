from fastapi import FastAPI
from pydantic import BaseModel
from difficulty_engine import DifficultyEngine

app = FastAPI()

engine = DifficultyEngine()


class DifficultyRequest(BaseModel):
    current_level: str
    correct_streak: int
    wrong_streak: int
    total_questions: int


@app.get("/")
def home():
    return {
        "message": "Difficulty Progression Engine Running"
    }


@app.post("/next-question")
def next_question(data: DifficultyRequest):

    # Question limit check
    if data.total_questions < 4 or data.total_questions > 7:
        return {
            "error":
            "Question count must be between 4 and 7"
        }

    next_level = engine.get_next_difficulty(
        current_level=data.current_level,
        correct_streak=data.correct_streak,
        wrong_streak=data.wrong_streak
    )

    return {
        "current_level": data.current_level,
        "next_level": next_level,
        "correct_streak": data.correct_streak,
        "wrong_streak": data.wrong_streak
    }