from .agents import (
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
                agent="Trend/Social Listener",
                action="research",
                summary=(
                    f"Collected "
                    f"{len(research.sources)} "
                    f"web sources."
                ),
            )
        )


        # 2. STRATEGIST

        strategy = self.strategy_agent.run(
            research,
            platform_hint
        )

        audit.append(
            AuditEvent(
                agent="Strategist",
                action="decide",
                summary=(
                    f"Selected "
                    f"{strategy.platform} "
                    f"for {strategy.audience}."
                ),
            )
        )


        # 3. CONTENT CREATOR

        draft = self.creator.run(
            research,
            strategy
        )

        audit.append(
            AuditEvent(
                agent="Content Creator",
                action="generate",
                summary=(
                    "Created initial "
                    "campaign draft."
                ),
            )
        )


        revisions = 0


        # 4. CRITIQUE / REVISION LOOP

        while True:

            safety = self.critic.run(
                research,
                strategy,
                draft
            )

            audit.append(
                AuditEvent(
                    agent="Brand Safety Critic",
                    action="audit",
                    decision=safety.decision,
                    summary=safety.rationale,
                )
            )


            # CRITIC APPROVES

            if safety.decision == "APPROVE":

                break


            # MAXIMUM REVISIONS

            if revisions >= MAX_REVISIONS:

                safety.rationale += (
                    " Maximum revision limit reached. "
                    "Human review is required."
                )

                break


            # CRITIC REJECTS

            revisions += 1


            draft = self.creator.run(
                research,
                strategy,
                previous=draft,
                critique=safety,
            )


            audit.append(
                AuditEvent(
                    agent="Content Creator",
                    action="revise",
                    summary=(
                        f"Revised draft using "
                        f"critic feedback, "
                        f"round {revisions}."
                    ),
                )
            )


        # 5. VISUAL AGENT

        visual = self.visual.run(
            research,
            strategy,
            draft
        )

        audit.append(
            AuditEvent(
                agent="Visual Design Prompter",
                action="generate",
                summary=(
                    "Created visual "
                    "production prompt."
                ),
            )
        )


        return OrchestrationResult(

            topic=topic,

            research=research,

            strategy=strategy,

            draft=draft,

            visual=visual,

            safety=safety,

            final_content=draft,

            revisions=revisions,

            audit_trail=audit,
        )