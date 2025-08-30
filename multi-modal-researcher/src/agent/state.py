
from typing_extensions import TypedDict


class ResearchStateInput(TypedDict):
    """State for the research and podcast generation workflow"""

    # Input fields
    topic: str
    video_url: str | None


class ResearchStateOutput(TypedDict):
    """State for the research and podcast generation workflow"""

    # Final outputs
    report: str | None
    podcast_script: str | None
    podcast_filename: str | None


class ResearchState(TypedDict):
    """State for the research and podcast generation workflow"""

    # Input fields
    topic: str
    video_url: str | None

    # Intermediate results
    search_text: str | None
    search_sources_text: str | None
    video_text: str | None

    # Final outputs
    report: str | None
    synthesis_text: str | None
    podcast_script: str | None
    podcast_filename: str | None
