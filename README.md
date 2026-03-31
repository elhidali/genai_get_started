# Nemotron Assistant

A lightweight AI chat assistant built with Flask and LangChain, powered by the **Nvidia Nemotron** model via OpenRouter. It returns structured JSON responses including a reply, a summary, and a sentiment score for each message.

---

## Getting started

### 1. Install dependencies

This project uses [uv](https://github.com/astral-sh/uv) for dependency management.

```bash
uv sync
```

### 2. Configure environment variables

Copy the example below into a `.env` file at the project root:

```env
OPENROUTER_API_KEY=your-api-key-here
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
```

### 3. Run the app

```bash
uv run app.py
```

Then open [http://localhost:5000](http://localhost:5000) in your browser.

---

## Project structure

```
├── app.py                  # Flask entry point
├── config/
│   ├── config.py           # All configuration (model, API, etc.)
│   └── system_prompt.md    # System prompt loaded at startup
├── ai/
│   ├── chain.py            # LangChain chain (model + prompt + parser)
│   └── schemas.py          # Pydantic response schema
├── routes/
│   └── generate.py         # HTTP route handlers
├── static/                 # CSS and JS
└── templates/              # HTML templates
```

---

## Configuration

All tunable settings live in [`config/config.py`](config/config.py):

| Variable | Description |
|---|---|
| `OPENROUTER_API_KEY` | Your OpenRouter API key (loaded from `.env`) |
| `OPENROUTER_BASE_URL` | OpenRouter base URL (loaded from `.env`) |
| `MODEL_ID` | The model to use (OpenRouter model string) |
| `MODEL_TEMPERATURE` | Sampling temperature — higher = more creative |

### Changing the model

Edit `MODEL_ID` in `config/config.py`:

```python
MODEL_ID = "nvidia/nemotron-3-super-120b-a12b:free"
```

Browse available models at [openrouter.ai/models](https://openrouter.ai/models).

### Changing the system prompt

Edit [`config/system_prompt.md`](config/system_prompt.md) — plain markdown, no code change needed. The file is read once at startup.

### Changing the response schema

Edit [`ai/schemas.py`](ai/schemas.py) to add, remove, or rename fields in the structured JSON response returned by the model.
