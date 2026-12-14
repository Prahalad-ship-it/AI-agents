class Orchestrator:

    def __init__(self):
        self.agents = {}

    # Register an agent
    def add_agent(self, agent):
        if agent.name in self.agents:
            raise ValueError(f"Agent '{agent.name}' is already registered.")
        self.agents[agent.name] = agent

    # Run every registered agent
    def run_all(self, task):
        results = []

        for agent in self.agents.values():
            result = agent.run(task)
            results.append(result)

        return results

    # Remove an agent
    def delete_agent(self, name):
        if name not in self.agents:
            raise ValueError(f"Agent '{name}' does not exist.")

        del self.agents[name]

    # Send a task to a specific agent
    def delegate_task(self, name, task):
        agent = self.agents.get(name)

        if agent is None:
            raise ValueError(f"Agent '{name}' does not exist.")

        return agent.run(task)
