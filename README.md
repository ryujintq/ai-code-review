# AI Code Review

A local Gradio app that reviews code using a locally-run LLM via
[Ollama](https://ollama.com).

Paste any code snippet into the UI, click **Review Code**, and get back a
markdown-formatted review covering language identification, best practices,
KISS/YAGNI adherence, and readability.

## Requirements

- Python 3.13+
- [Ollama](https://ollama.com) running locally on port 11434
- The model referenced in `main.py` pulled in Ollama (default: `gemma4:e4b`).
  Change to whatever local model you want.

## Setup

````bash
# Install dependencies
uv sync

## Usage

```bash
uv run main.py
````

Then open the URL printed in the terminal (usually `http://127.0.0.1:7860`).

## Configuration

To switch models, edit the `model` variable at the top of `main.py`:

```python
model = 'gemma4:e4b'  # change to any model available in your Ollama instance
```
