[22:30, 8/20/2026] .: from .agents import (
    StrategyAgent,
    ContentCreatorAgent,
    VisualPromptAgent,
    BrandSafetyCriticAgent,
)

from .config import MAX_REVISIONS

from .models import (
    AuditEvent,
    OrchestrationResult,
)

from .research import research_topic


class SocialMediaOrchestrator:

    def _init_(self):

        self.strategy_agent = StrategyAgent()

        self.creator = ContentCreatorAgent()

        self.visual = VisualPromptAgent()

        self.critic = BrandSafetyCriticAgent()


    def run(
        self,
        topic: str,
        platform_hint: str | None = None
    ) -> OrchestrationResult:

        audit = []


        # 1. TREND LISTENER

        research = research_topic(topic)

        audit.append(
            AuditEvent(
           …
[22:31, 8/20/2026] .: import argparse
import json

from .orchestrator import (
    SocialMediaOrchestrator
)


def main():

    parser = argparse.ArgumentParser(
        description=(
            "Multi-agent corporate "
            "social media generator"
        )
    )

    parser.add_argument(
        "--topic",
        required=True
    )

    parser.add_argument(
        "--platform",
        default=None
    )

    args = parser.parse_args()


    result = SocialMediaOrchestrator().run(

        topic=args.topic,

        platform_hint=args.platform
    )


    print(
        json.dumps(
            result.model_dump(),
            indent=2,
            ensure_ascii=False
        )
    )


if _name_ == "_main_":
    main()