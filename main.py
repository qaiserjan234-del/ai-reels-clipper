from fastapi import FastAPI

app = FastAPI(title="AI Reels Clipper")

@app.get("/")
def home():
    return {
        "status": "online",
        "message": "AI Reels Clipper Backend is running"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}
