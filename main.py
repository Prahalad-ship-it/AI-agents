from orchestrator import Orchestrator
from ResearchAgent import ResearchAgent
from model_client import ModelClient

orchestrator = Orchestrator()
model = ModelClient()

research = ResearchAgent(
    "Research",
    "Handles research tasks",
    model,
)

orchestrator.add_agent(research)

try:
    result = orchestrator.delegate_task("Research", "Neural Interfaces")
    print(result)
except RuntimeError as exc:
    print(f"JARVIS could not complete the task: {exc}")
