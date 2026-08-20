from src.models import (
    ContentDraft,
    SafetyReview,
    Strategy
)


def test_content_draft():

    draft = ContentDraft(

        platform="LinkedIn",

        headline="AI in education",

        body="A useful post.",

        hashtags=["#AI"],
    )

    assert draft.platform == "LinkedIn"


def test_safety_review():

    review = SafetyReview(

        decision="APPROVE",

        score=92,

        risks=[],

        required_changes=[],

        rationale="Safe and supported.",
    )

    assert review.score == 92


def test_strategy():

    strategy = Strategy(

        platform="Instagram",

        audience="Young professionals",

        tone="Informative",

        angle="Practical impact",

        objective="Awareness",

        call_to_action="Learn more",
    )

    assert strategy.platform == "Instagram"