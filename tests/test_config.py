import importlib
from unittest.mock import patch

import pytest

import app.config as config


def test_environment_configuration():
    assert config.OLLAMA_API_URL
    assert config.MODEL_NAME


def test_missing_model_name(monkeypatch):
    monkeypatch.setenv(
        "OLLAMA_API_URL",
        "http://localhost:11434/api/chat"
    )
    monkeypatch.delenv("MODEL_NAME", raising=False)

    with patch("dotenv.load_dotenv"):
        with pytest.raises(
            RuntimeError,
            match="MODEL_NAME is not configured."
        ):
            importlib.reload(config)

    monkeypatch.setenv("MODEL_NAME", "qwen3-local")
    importlib.reload(config)