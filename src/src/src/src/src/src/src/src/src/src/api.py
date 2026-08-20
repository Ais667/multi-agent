from fastapi import FastAPI
from pydantic import BaseModel

from .orchestrator import (
    SocialMediaOrchestrator
)


app = FastAPI(
    title="Corporate Social Media Multi-Agent System",
    version="1.0.0"
)


class GenerateRequest(BaseModel):

    topic: str

    platform_hint: str | None = None


@app.get("/")
def health():

    return {
        "status": "ok",
        "service": (
            "corporate-social-media-"
            "multi-agent"
        )
    }


@app.post("/generate")
def generate(
    request: GenerateRequest
):

    result = SocialMediaOrchestrator().run(

        topic=request.topic,

        platform_hint=request.platform_hint
    )

    return result.model_dump()