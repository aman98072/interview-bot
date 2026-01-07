from fastapi import FastAPI
from app.api.routes import router

# fastAPI App initialize
app = FastAPI(
    title = 'GenAI Interview Bot',
    description = 'Interview preparation using LLMs',
    version = '1.0.0'
)

# Routes register
app.include_router(router)


