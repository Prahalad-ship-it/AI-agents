from unittest.mock import Mock

import pytest

from ResearchAgent import ResearchAgent


def test_research_agent_uses_model_and_does_not_claim_web_research():
    model = Mock()
    model.complete.return_value = "Answer"
    agent = ResearchAgent("Research", "Research tasks", model)

    assert agent.run("Neural interfaces") == "Answer"
    prompt = model.complete.call_args.args[0]
    assert "Neural interfaces" in prompt
    assert "web sources were checked" in prompt


@pytest.mark.parametrize("task", ["", "  ", None])
def test_empty_or_invalid_task_is_rejected(task):
    agent = ResearchAgent("Research", "Research tasks")
    with pytest.raises(ValueError, match="non-empty"):
        agent.run(task)


def test_model_failure_is_not_hidden():
    model = Mock()
    model.complete.side_effect = RuntimeError("model unavailable")
    agent = ResearchAgent("Research", "Research tasks", model)

    with pytest.raises(RuntimeError, match="model unavailable"):
        agent.run("question")


def test_without_model_keeps_existing_placeholder_behavior():
    agent = ResearchAgent("Research", "Research tasks")
    assert agent.run("question") == "Researching: question"
