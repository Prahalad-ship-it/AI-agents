# Milestone 1: Reliability and Engineering Fixes

Read AGENTS.md and inspect my existing project before making changes.

I have successfully connected my existing ResearchAgent architecture to Qwen through LM Studio.

I want to finish Milestone 1 before adding new features.

## Tasks

1. Fix empty-task validation in ResearchAgent.
2. Improve error handling in main.py, including unknown agents.
3. Prevent accidental duplicate agent registration.
4. Make main.py safe to import using a main() function and an import guard.
5. Review how run_all() handles agent failures. Explain the design options and recommend one before changing it.
6. Update README.md and AGENTS.md if necessary to reflect the actual implementation.
7. Add or improve pytest tests for all eight required scenarios:
   - Successful model response.
   - LM Studio server unavailable.
   - Empty input.
   - Invalid model configuration.
   - Empty model response.
   - API timeout.
   - Agent execution failure.
   - Unknown agent.

## Rules

- Do not add new agents.
- Do not introduce new frameworks.
- Do not unnecessarily rewrite working code.
- Use mocks for isolated tests.
- Do not claim a real LM Studio integration test passed unless it actually ran.
- Explain each proposed change before implementing it.
- After implementation, explain every changed file and why it was changed.
- Run the tests and report actual results.
- Verify that the original python main.py workflow still works.

My goal is to understand the engineering decisions, not just receive generated code.