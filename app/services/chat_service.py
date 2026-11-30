import httpx
from app.config import OLLAMA_API_URL, MODEL_NAME

def generate_assistant_response(message: str) -> str:
    payload = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "user",
                "content": message
            }
        ],
        "stream": False
    }

    try:
        response = httpx.post(
            OLLAMA_API_URL,
            json=payload,
            timeout=120.0
        )

        response.raise_for_status()

        result = response.json()

        return result["message"]["content"]

    except httpx.TimeoutException:
        raise RuntimeError("The AI model took too long to respond.")

    except httpx.RequestError:
        raise RuntimeError("Could not connect to the AI model.")

    except httpx.HTTPStatusError:
        raise RuntimeError("The AI model returned an error.")