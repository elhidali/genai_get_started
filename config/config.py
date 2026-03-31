import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY: str | None = os.environ.get("OPENROUTER_API_KEY")
OPENROUTER_BASE_URL: str = os.environ.get("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
MODEL_ID: str = "nvidia/nemotron-3-super-120b-a12b:free"
MODEL_TEMPERATURE: float = 0.85

_prompt_file: Path = Path(__file__).parent / "system_prompt.md"
SYSTEM_PROMPT: str = _prompt_file.read_text(encoding="utf-8")
