# JARVIS

A small multi-agent assistant prototype. `main.py` sends a sample task through
the Orchestrator to a ResearchAgent, which uses the OpenAI-compatible LM Studio
API. Generated answers are model output; the current ResearchAgent does not
search the web or verify claims against sources.

## Setup

1. Install Python 3.12+ and LM Studio.
2. In the project directory, install the dependency with `python -m pip install -r requirements.txt`.
3. Start the LM Studio server at `http://127.0.0.1:1234/v1` and load a chat model such as Qwen.
4. Optionally set `LM_STUDIO_BASE_URL` or `LM_STUDIO_API_KEY` in the environment. LM Studio's local server does not require a real API key; the client uses a placeholder when none is set.
5. Run `python main.py`. The client discovers model IDs from the server and uses the first non-embedding model. Requests allow up to 90 seconds and cap output at 256 tokens.

To run automated tests, install pytest and run `python -m pytest`.

The real model request requires LM Studio to be running. Tests mock the SDK and do not prove real model behavior.
