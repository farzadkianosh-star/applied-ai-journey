from fastapi.testclient import TestClient
from unittest.mock import patch
from app.exceptions import AIConnectionError
from app.main import app


client = TestClient(app)


def test_chat_endpoint_success():
    with patch(
        "app.main.generate_assistant_response",
        return_value="سلام! من دستیار هوشمند تو هستم."
    ):
        response = client.post(
            "/chat",
            json={"message": "سلام"}
        )

    assert response.status_code == 200

    assert response.json() == {
        "user_message": "سلام",
        "assistant_message": "سلام! من دستیار هوشمند تو هستم.",
        "status": "success"
    }

def test_chat_endpoint_validation_error():
    response = client.post(
        "/chat",
        json={"text": "سلام"}  # Invalid field name, should be 'message'
    )

    assert response.status_code == 422

def test_chat_endpoint_service_error():
    with patch(
        "app.main.generate_assistant_response",
        side_effect=AIConnectionError(
    "Could not connect to the AI model."
)
    ):
        response = client.post(
            "/chat",
            json={"message": "سلام"}
        )

    assert response.status_code == 503

    assert response.json() == {
        "detail": "Could not connect to the AI model."
    }