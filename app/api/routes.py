from fastapi import APIRouter
from app.services.interview import askQuestionAndResponse
from app.models.schemas import InterviewRequest

# Router object
router = APIRouter()

@router.post("/ask_interview_question")
def interviewBot(request: InterviewRequest):
    topic = request.topic
    response = askQuestionAndResponse(topic)

    # json return 
    return {
        "topic": topic,
        "response": response
    }