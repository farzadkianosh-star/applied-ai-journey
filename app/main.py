from fastapi import FastAPI
from fastapi import FastAPI, HTTPException
from app.services.chat_service import generate_assistant_response
from app.schemas.chat import ChatRequest, ChatResponse


app = FastAPI(
    title="AI Personal Assistant",
    description="An AI-powered personal and work assistant",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "message": "AI Personal Assistant API is running!",
        "status": "success"
    }

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        assistant_message = generate_assistant_response(request.message)

        return {
            "user_message": request.message,
            "assistant_message": assistant_message,
            "status": "success"
        }

    except RuntimeError as error:
        raise HTTPException(
            status_code=503,
            detail=str(error)
        )
