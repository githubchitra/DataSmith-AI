"""Minimal script to verify local Ollama connectivity and llama3.2:3b inference."""

from __future__ import annotations

import sys
import requests

OLLAMA_BASE_URL = "http://localhost:11434"
MODEL_NAME = "llama3.2:3b"
DEFAULT_PROMPT = (
    "Reply in one short sentence confirming you are ready to assist DataSmith AI."
)


def check_ollama_and_model(
    base_url: str = OLLAMA_BASE_URL,
    model_name: str = MODEL_NAME,
    timeout: float = 10.0,
) -> list[str]:
    """Verify Ollama is reachable and the required model is available."""
    tags_url = f"{base_url.rstrip('/')}/api/tags"
    response = requests.get(tags_url, timeout=timeout)
    response.raise_for_status()
    payload = response.json()
    models = [m.get("name", "") for m in payload.get("models", [])]

    if model_name not in models:
        available = ", ".join(models) if models else "none"
        raise RuntimeError(
            f"Model '{model_name}' not found in Ollama. Available models: {available}"
        )
    return models


def send_prompt(
    prompt: str = DEFAULT_PROMPT,
    base_url: str = OLLAMA_BASE_URL,
    model_name: str = MODEL_NAME,
    timeout: float = 120.0,
) -> dict:
    """Send a single non-streaming prompt to Ollama and return the JSON payload."""
    generate_url = f"{base_url.rstrip('/')}/api/generate"
    response = requests.post(
        generate_url,
        json={
            "model": model_name,
            "prompt": prompt,
            "stream": False,
        },
        timeout=timeout,
    )
    response.raise_for_status()
    return response.json()


def main() -> int:
    prompt = " ".join(sys.argv[1:]).strip() or DEFAULT_PROMPT
    try:
        models = check_ollama_and_model()
        print(f"[OK] Connected to Ollama at {OLLAMA_BASE_URL}")
        print(f"[OK] Available models: {', '.join(models)}")
        print(f"[..] Sending prompt to '{MODEL_NAME}': {prompt!r}")

        result = send_prompt(prompt=prompt)
        reply = result.get("response", "").strip()
        if not reply:
            print("[ERR] Ollama returned an empty response.", file=sys.stderr)
            return 1

        print(f"[OK] Response received:\n{reply}")
        return 0
    except requests.ConnectionError as exc:
        print(
            f"[ERR] Cannot connect to Ollama at {OLLAMA_BASE_URL}. "
            f"Ensure Ollama is running. Details: {exc}",
            file=sys.stderr,
        )
        return 1
    except requests.Timeout as exc:
        print(f"[ERR] Request to Ollama timed out: {exc}", file=sys.stderr)
        return 1
    except requests.HTTPError as exc:
        print(f"[ERR] Ollama returned an HTTP error: {exc}", file=sys.stderr)
        return 1
    except RuntimeError as exc:
        print(f"[ERR] {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
