from unittest.mock import patch, Mock
import httpx
from app.services.chat_service import generate_assistant_response
import pytest
from app.exceptions import (
    AIConnectionError,
    AITimeoutError,
    AIResponseError
)
def test_generate_assistant_response():
    fake_response = Mock()

    fake_response.json.return_value = {
        "message": {
            "content": "سلام! من دستیار هوشمند تو هستم."
        }
    }

    with patch("app.services.chat_service.httpx.post") as mock_post:
        mock_post.return_value = fake_response

        result = generate_assistant_response("سلام")

    assert result == "سلام! من دستیار هوشمند تو هستم."

def test_generate_assistant_response_connection_error():
    with patch(
        "app.services.chat_service.httpx.post",
        side_effect=httpx.ConnectError("Connection failed")
    ):
        with pytest.raises(AIConnectionError) as exc_info:
            generate_assistant_response("سلام")

        assert str(exc_info.value) == "Could not connect to the AI model."


def test_generate_assistant_response_timeout():
    with patch(
        "app.services.chat_service.httpx.post",
        side_effect=httpx.TimeoutException("Request timed out")
    ):
        with pytest.raises(AITimeoutError) as exc_info:
            generate_assistant_response("سلام")

        assert str(exc_info.value) == "The AI model took too long to respond."

def test_generate_assistant_response_http_error():
    fake_response = httpx.Response(
        500,
        request=httpx.Request(
            "POST",
            "http://localhost:11434/api/chat"
        )
    )

    with patch(
        "app.services.chat_service.httpx.post",
        return_value=fake_response
    ):
        with pytest.raises(AIResponseError) as exc_info:
            generate_assistant_response("سلام")
        assert str(exc_info.value) == "The AI model returned an HTTP error."

def test_generate_assistant_response_invalid_json():
    fake_response = httpx.Response(
        200,
        content=b"invalid json",
        request=httpx.Request(
            "POST",
            "http://localhost:11434/api/chat"
        )
    )

    with patch(
        "app.services.chat_service.httpx.post",
        return_value=fake_response
    ):
        with pytest.raises(AIResponseError) as exc_info:
            generate_assistant_response("سلام")

    assert str(exc_info.value) == "The AI model returned invalid JSON."


def test_generate_assistant_response_missing_message():
    fake_response = httpx.Response(
        200,
        json={"error": "Model failed"},
        request=httpx.Request(
            "POST",
            "http://localhost:11434/api/chat"
        )
    )

    with patch(
        "app.services.chat_service.httpx.post",
        return_value=fake_response
    ):
        with pytest.raises(AIResponseError) as exc_info:
            generate_assistant_response("سلام")

    assert str(exc_info.value) == "The AI model response is missing message data."


def test_generate_assistant_response_invalid_content():
    fake_response = httpx.Response(
        200,
        json={
            "message": {
                "content": 123
            }
        },
        request=httpx.Request(
            "POST",
            "http://localhost:11434/api/chat"
        )
    )

    with patch(
        "app.services.chat_service.httpx.post",
        return_value=fake_response
    ):
        with pytest.raises(AIResponseError) as exc_info:
            generate_assistant_response("سلام")

    assert str(exc_info.value) == "The AI model returned invalid message content."