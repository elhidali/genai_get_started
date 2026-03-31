import time
from flask import Blueprint, request, jsonify, render_template
from werkzeug.wrappers import Response

from config.config import SYSTEM_PROMPT
from ai.chain import get_response

bp = Blueprint("generate", __name__)


@bp.get("/")
def index() -> str:
    return render_template("index.html")


@bp.post("/generate")
def generate() -> tuple[Response, int] | Response:
    data = request.json
    user_message: str | None = data.get("message")
    history: list[dict] = data.get("history", [])

    if not user_message:
        return jsonify({"error": "Missing message"}), 400

    start: float = time.time()
    try:
        result: dict = get_response(SYSTEM_PROMPT, user_message, history)
        result["duration"] = time.time() - start
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
