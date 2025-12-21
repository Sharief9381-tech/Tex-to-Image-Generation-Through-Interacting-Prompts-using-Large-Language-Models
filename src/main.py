"""Main FastAPI application for Text-to-Image Generation"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from src.config import config
import uvicorn

app = FastAPI(
    title="Text-to-Image Generation API",
    description="Generate images from text prompts using Large Language Models",
    version="0.1.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class PromptRequest(BaseModel):
    """Request model for image generation"""
    prompt: str
    num_steps: int = config.NUM_INFERENCE_STEPS
    guidance_scale: float = config.GUIDANCE_SCALE

class HealthResponse(BaseModel):
    """Health check response model"""
    status: str
    version: str

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "version": "0.1.0"}

@app.post("/api/generate")
async def generate_image(request: PromptRequest):
    """Generate image from text prompt"""
    try:
        # TODO: Implement image generation logic
        return {"message": "Image generation endpoint", "prompt": request.prompt}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host=config.HOST, port=config.PORT)
