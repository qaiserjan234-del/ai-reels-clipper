
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, HttpUrl

app = FastAPI(title="AI Reels Clipper")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ClipRequest(BaseModel):
    video_url: HttpUrl
    duration: int = 60

@app.get("/")
def home():
    return {"status": "online", "message": "AI Reels Clipper"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/create-clips")
def create_clips(request: ClipRequest):
    return {
        "status": "pending",
        "message": "Video processing service is not configured yet.",
        "video_url": str(request.video_url),
        "duration": request.duration
    }
