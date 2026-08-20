from .llm import ask_json

from .models import (
    ResearchReport,
    Strategy,
    ContentDraft,
    VisualPrompt,
    SafetyReview,
)


class StrategyAgent:

    name = "Strategist"

    def run(
        self,
        research: ResearchReport,
        platform_hint: str | None = None
    ) -> Strategy:

        return ask_json(

            system="""
You are the Strategy Agent.

You receive research from another agent.

Your job is to determine the best social-media
strategy for the topic.

Evaluate:

- target audience
- platform
- tone
- campaign objective
- content angle
- call to action
- possible risks

Do not blindly follow the platform hint.

Make an independent strategic decision.
""",

            user=f"""
Research:

{research.model_dump_json(indent=2)}

Platform hint:

{platform_hint or "none"}

Return ONLY valid JSON:

{{
    "platform": "LinkedIn|X|Instagram",
    "audience": "string",
    "tone": "string",
    "angle": "string",
    "objective": "string",
    "call_to_action": "string",
    "risk_notes": ["string"]
}}
""",

            schema=Strategy,
        )


class ContentCreatorAgent:

    name = "Content Creator"

    def run(
        self,
        research: ResearchReport,
        strategy: Strategy,
        previous: ContentDraft | None = None,
        critique: SafetyReview | None = None,
    ) -> ContentDraft:

        revision_context = ""

        if previous and critique:

            revision_context = f"""

Previous draft:

{previous.model_dump_json(indent=2)}


Brand Safety Critic feedback:

{critique.model_dump_json(indent=2)}


Revise the draft.

Address every reasonable issue
identified by the critic.
"""

        return ask_json(

            system="""
You are the Content Creator Agent.

Your job is to write a professional
corporate social-media post.

Use only information supported
by the research.

Avoid:

- fabricated facts
- unsupported claims
- inflammatory language
- misleading statements

If this is a revision, use the
Brand Safety Critic feedback
to improve the previous draft.
""",

            user=f"""

Research:

{research.model_dump_json(indent=2)}


Strategy:

{strategy.model_dump_json(indent=2)}


{revision_context}


Return ONLY valid JSON:

{{
    "platform": "{strategy.platform}",
    "headline": "short headline",
    "body": "final social post",
    "hashtags": ["#example"]
}}
""",

            schema=ContentDraft,
        )


class VisualPromptAgent:

    name = "Visual Design Prompter"

    def run(
        self,
        research: ResearchReport,
        strategy: Strategy,
        draft: ContentDraft
    ) -> VisualPrompt:

        return ask_json(

            system="""
You are the Visual Design Prompter Agent.

Create a professional prompt for an
image-generation model.

The image should support the campaign.

Do not request:

- copyrighted characters
- company logos
- fake endorsements
- misleading depictions of real people
""",

            user=f"""

Strategy:

{strategy.model_dump_json(indent=2)}


Draft:

{draft.model_dump_json(indent=2)}


Research:

{research.model_dump_json(indent=2)}


Return ONLY valid JSON:

{{
    "prompt": "detailed visual generation prompt",
    "negative_prompt": "things to avoid",
    "aspect_ratio": "1:1|4:5|16:9"
}}
""",

            schema=VisualPrompt,
        )


class BrandSafetyCriticAgent:

    name = "Brand Safety Critic"

    def run(
        self,
        research: ResearchReport,
        strategy: Strategy,
        draft: ContentDraft
    ) -> SafetyReview:

        return ask_json(

            system="""
You are the Brand Safety Critic Agent.

You are an independent adversarial reviewer.

Audit the content for:

1. factual accuracy
2. reputational risk
3. misleading claims
4. legal and ethical concerns
5. platform suitability
6. unnecessary controversy
7. unsupported claims

Use APPROVE only if the content
is publishable.

Use REVISE when changes are needed.

Never approve content simply because
another agent created it.

You are the quality-control gate.
""",

            user=f"""

Research:

{research.model_dump_json(indent=2)}


Strategy:

{strategy.model_dump_json(indent=2)}


Draft:

{draft.model_dump_json(indent=2)}


Return ONLY valid JSON:

{{
    "decision": "APPROVE|REVISE",
    "score": 0,
    "risks": ["specific risk"],
    "required_changes": ["specific revision"],
    "rationale": "short audit explanation"
}}
""",

            schema=SafetyReview,
        )