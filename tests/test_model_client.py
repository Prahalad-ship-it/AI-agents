from types import SimpleNamespace
from unittest.mock import Mock

import pytest
from openai import APIConnectionError

from model_client import ModelClient, ModelClientError


def make_client(models=None, content="answer"):
    client = ModelClient.__new__(ModelClient)
    client.client = Mock()
    client.client.models.list.return_value.data = [
        SimpleNamespace(id=model_id) for model_id in (models or ["qwen-local"])
    ]
    client.client.chat.completions.create.return_value.choices = [
        SimpleNamespace(message=SimpleNamespace(content=content))
    ]
    return client


def test_lists_models_and_uses_first_chat_model():
    client = make_client(["text-embedding-test", "qwen-local"])
    assert client.list_models() == ["text-embedding-test", "qwen-local"]
    assert client.complete("hello") == "answer"
    assert client.client.chat.completions.create.call_args.kwargs["model"] == "qwen-local"
    assert client.client.chat.completions.create.call_args.kwargs["max_tokens"] == 256


def test_explicit_model_skips_model_discovery():
    client = make_client()
    assert client.complete("hello", model="chosen-model") == "answer"
    client.client.models.list.assert_not_called()


def test_empty_prompt_is_rejected():
    with pytest.raises(ValueError):
        make_client().complete("  ")


def test_empty_model_response_is_rejected():
    with pytest.raises(ModelClientError, match="empty response"):
        make_client(content=" ").complete("hello")


def test_connection_failure_is_reported():
    client = make_client()
    client.client.models.list.side_effect = APIConnectionError(request=Mock())
    with pytest.raises(ModelClientError, match="Could not list"):
        client.list_models()
