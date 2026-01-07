from app.prompts.interview import askInterviewQues
from app.core.llm_client import llmResponse

def askQuestionAndResponse(question): 
    message = askInterviewQues(question)
    result = llmResponse(message)
    return result