"""OpenAI client helpers with local fallback behavior."""

from __future__ import annotations
from dotenv import load_dotenv
import os
from openai import OpenAI
OPENAI_API_KEY = os.getenv(
    "OPENAI_API_KEY"
)

def get_client() -> OpenAI | None:
    """Return an OpenAI client when credentials are configured."""
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        return None

    return OpenAI(api_key=api_key)


def generate_completion(prompt: str, model: str = "gpt-4.1-mini") -> str:
    """Generate a completion, or return a deterministic fallback without an API key."""
    client = get_client()

    if client is None:
        return (
            "AI generation is unavailable because OPENAI_API_KEY is not configured. "
            "The local analysis pipeline still completed successfully."
        )

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    return response.choices[0].message.content or ""