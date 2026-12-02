import httpx

from app.config import OLLAMA_API_URL, MODEL_NAME
from app.exceptions import (
    AIConnectionError,
    AITimeoutError,
    AIResponseError
)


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

        try:
            result = response.json()
        except ValueError:
            raise AIResponseError(
                "The AI model returned invalid JSON."
            )

        if not isinstance(result, dict):
            raise AIResponseError(
                "The AI model returned an invalid response structure."
            )

        message_data = result.get("message")

        if not isinstance(message_data, dict):
            raise AIResponseError(
                "The AI model response is missing message data."
            )

        assistant_message = message_data.get("content")

        if not isinstance(assistant_message, str) or not assistant_message.strip():
            raise AIResponseError(
                "The AI model returned invalid message content."
            )

        return assistant_message

    except httpx.TimeoutException:
        raise AITimeoutError(
            "The AI model took too long to respond."
        )

    except httpx.RequestError:
        raise AIConnectionError(
            "Could not connect to the AI model."
        )

    except httpx.HTTPStatusError:
        raise AIResponseError(
            "The AI model returned an HTTP error."
        )