import pytest

from orchestrator import Orchestrator


class FakeAgent:
    def __init__(self, name, result="result"):
        self.name = name
        self.result = result
        self.tasks = []

    def run(self, task):
        self.tasks.append(task)
        if isinstance(self.result, Exception):
            raise self.result
        return self.result


def test_delegates_task_and_returns_agent_output():
    orchestrator = Orchestrator()
    agent = FakeAgent("research", result={"answer": "verified"})
    orchestrator.add_agent(agent)

    assert orchestrator.delegate_task("research", "question") == {"answer": "verified"}
    assert agent.tasks == ["question"]


def test_missing_agent_and_empty_run_are_handled():
    orchestrator = Orchestrator()

    assert orchestrator.run_all("question") == []
    with pytest.raises(ValueError, match="does not exist"):
        orchestrator.delegate_task("unknown", "question")


def test_duplicate_registration_does_not_replace_agent():
    orchestrator = Orchestrator()
    original = FakeAgent("research", "original")
    orchestrator.add_agent(original)

    with pytest.raises(ValueError, match="already registered"):
        orchestrator.add_agent(FakeAgent("research", "replacement"))

    assert orchestrator.delegate_task("research", "question") == "original"


def test_agent_failure_propagates_and_run_all_preserves_multiple_outputs():
    orchestrator = Orchestrator()
    orchestrator.add_agent(FakeAgent("first", result=RuntimeError("agent failed")))
    with pytest.raises(RuntimeError, match="agent failed"):
        orchestrator.run_all("question")

    orchestrator = Orchestrator()
    first, second = FakeAgent("first", 1), FakeAgent("second", None)
    orchestrator.add_agent(first)
    orchestrator.add_agent(second)
    assert orchestrator.run_all("question") == [1, None]
    assert first.tasks == second.tasks == ["question"]
