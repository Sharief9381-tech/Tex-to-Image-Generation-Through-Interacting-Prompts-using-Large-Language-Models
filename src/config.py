import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Configuration class for the application"""
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    HF_API_TOKEN = os.getenv("HF_API_TOKEN")
    MODEL_NAME = os.getenv("MODEL_NAME", "stabilityai/stable-diffusion-xl-base-1.0")
    HOST = os.getenv("HOST", "localhost")
    PORT = int(os.getenv("PORT", 8000))
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"
    NUM_INFERENCE_STEPS = int(os.getenv("NUM_INFERENCE_STEPS", 50))
    GUIDANCE_SCALE = float(os.getenv("GUIDANCE_SCALE", 7.5))
    IMAGE_OUTPUT_SIZE = int(os.getenv("IMAGE_OUTPUT_SIZE", 512))

config = Config()
