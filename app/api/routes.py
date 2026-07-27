from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any

router = APIRouter()

# In-memory storage for answers
answers_storage = {}

class Question(BaseModel):
    id: int
    text: str
    type: str  # "text", "single_choice", "multiple_choice"
    options: List[str] = None

class Answer(BaseModel):
    question_id: int
    answer: Any

class QuestionnaireResponse(BaseModel):
    message: str
    questions: List[Question]

class AnswerResponse(BaseModel):
    message: str
    saved_answers: Dict[str, Any]

@router.get("/welcome")
async def read_root():
    return {"message": "Welcome to the Questionnaire API!"}

@router.get("/questions", response_model=QuestionnaireResponse)
async def get_questions():
    """Get all questionnaire questions"""
    questions = [
        Question(id=1, text="What is your favorite programming language?", type="text"),
        Question(id=2, text="How would you rate your Python skills?", type="single_choice", options=["Beginner", "Intermediate", "Advanced"]),
        Question(id=3, text="Which frameworks do you use?", type="multiple_choice", options=["FastAPI", "Django", "Flask", "React"]),
        Question(id=4, text="How many years of experience do you have?", type="text"),
        Question(id=5, text="What is your preferred development environment?", type="text")
    ]
    return QuestionnaireResponse(
        message="Questionnaire questions retrieved successfully",
        questions=questions
    )

@router.post("/answers", response_model=AnswerResponse)
async def save_answers(answers: List[Answer]):
    """Save user answers to memory storage"""
    # Store answers in memory
    for answer in answers:
        answers_storage[f"question_{answer.question_id}"] = answer.answer
    
    return AnswerResponse(
        message="Answers saved successfully",
        saved_answers=answers_storage
    )

@router.get("/answers")
async def get_answers():
    """Get all saved answers (for debugging/admin purposes)"""
    return {"answers": answers_storage}
