from baseagent import BaseAgent

class ResearchAgent(BaseAgent):

    def __init__(self, name, description, model_client=None):
        super().__init__(name, description)
        self.model_client = model_client

    def execute(self, task):
        if not isinstance(task, str) or not task.strip():
            raise ValueError("task must be a non-empty string")
        if self.model_client is None:
            return f"Researching: {task}"
        return self.model_client.complete(
            "Answer this research request in a concise paragraph of at most five sentences. "
            "State when claims are uncertain, and do not "
            f"imply that web sources were checked unless they were provided.\n\n{task}"
        )
