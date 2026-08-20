from tavily import TavilyClient

from .config import TAVILY_API_KEY
from .models import (
    ResearchItem,
    ResearchReport
)


def research_topic(topic: str) -> ResearchReport:

    if not TAVILY_API_KEY:
        raise RuntimeError(
            "TAVILY_API_KEY is missing. Add it to .env."
        )

    client = TavilyClient(
        api_key=TAVILY_API_KEY
    )

    results = client.search(
        query=f"latest developments and credible news about {topic}",
        search_depth="advanced",
        max_results=6,
        include_answer=True,
    )

    items = []
    findings = []

    if results.get("answer"):
        findings.append(
            results["answer"]
        )

    for result in results.get("results", []):

        item = ResearchItem(
            title=result.get(
                "title",
                "Untitled"
            ),
            url=result.get(
                "url",
                ""
            ),
            summary=result.get(
                "content",
                ""
            )[:800],
            relevance=(
                "Potentially useful current "
                "context for the campaign."
            ),
        )

        items.append(item)

    findings.extend(
        item.summary
        for item in items[:5]
    )

    return ResearchReport(
        topic=topic,
        findings=findings,
        sources=items,
    )