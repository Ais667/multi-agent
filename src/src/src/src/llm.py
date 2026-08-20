import json
from typing import Type, TypeVar

from anthropic import Anthropic
from pydantic import BaseModel

from .config import ANTHROPIC_API_KEY, ANTHROPIC_MODEL


T = TypeVar("T", bound=BaseModel)

client = Anthropic(
    api_key=ANTHROPIC_API_KEY
)


def ask_json(
    system: str,
    user: str,
    schema: Type[T]
) -> T:

    response = client.messages.create(
        model=ANTHROPIC_MODEL,
        max_tokens=2500,
        system=system,
        messages=[
            {
                "role": "user",
                "content": user
            }
        ],
    )

    text = "\n".join(
        block.text
        for block in response.content
        if getattr(block, "type", None) == "text"
    ).strip()

    if text.startswith(""):
        text = (
            text
            .replace("json", "")
            .replace("```", "")
            .strip()
        )

    data = json.loads(text)

    return schema.model_validate(data