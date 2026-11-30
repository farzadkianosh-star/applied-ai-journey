import os

from dotenv import load_dotenv


load_dotenv()


OLLAMA_API_URL = os.getenv("OLLAMA_API_URL")
MODEL_NAME = os.getenv("MODEL_NAME")


if not OLLAMA_API_URL:
    raise RuntimeError("OLLAMA_API_URL is not configured.")

if not MODEL_NAME:
    raise RuntimeError("MODEL_NAME is not configured.")
