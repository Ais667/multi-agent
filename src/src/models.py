from typing import List, Optional
from pydantic import BaseModel, Field


class ResearchItem(BaseModel):
    title: str
    url: str
    summary: str
    relevance: str


class ResearchReport(BaseModel):
    topic: str
    findings: List[str] = Field(default_factory=list)
    sources: List[ResearchItem] = Field(default_factory=list)


class Strategy(BaseModel):
    platform: str
    audience: str
    tone: str
    angle: str
    objective: str
    call_to_action: str
    risk_notes: List[str] = Field(default_factory=list)


class ContentDraft(BaseModel):
    platform: str
    headline: str
    body: str
    hashtags: List[str] = Field(default_factory=list)


class VisualPrompt(BaseModel):
    prompt: str
    negative_prompt: str
    aspect_ratio: str


class SafetyReview(BaseModel):
    decision: str
    score: int = Field(ge=0, le=100)
    risks: List[str] = Field(default_factory=list)
    required_changes: List[str] = Field(default_factory=list)
    rationale: str


class AuditEvent(BaseModel):
    agent: str
    action: str
    decision: Optional[str] = None
    summary: str


class OrchestrationResult(BaseModel):
    topic: str
    research: ResearchReport
    strategy: Strategy
    draft: ContentDraft
    visual: VisualPrompt
    safety: SafetyReview
    final_content: ContentDraft
    revisions: int
    audit_trail: List[AuditEvent] = Field(default_factory=list