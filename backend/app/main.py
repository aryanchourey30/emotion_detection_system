from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.emotion import router as emotion_router


app = FastAPI(
    title="Real-Time Emotion Detection API",
    description="Detects faces with MediaPipe and predicts emotions with FER.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(emotion_router)


@app.get("/")
def health_check():
    return {"status": "ok", "message": "Emotion Detection API is running"}
