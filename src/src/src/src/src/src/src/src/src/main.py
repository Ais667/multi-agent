import argparse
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