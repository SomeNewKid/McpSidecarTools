"""AI agent that generates a basic HTML page."""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from agents import Agent

_OUTPUT_DIRECTORY = Path("/sandbox-output")
_SITE_DIRECTORY = _OUTPUT_DIRECTORY / "site"
_DEFAULT_MODEL = "gpt-5-mini"
_AGENT_PROMPT = """
Create a single basic-style HTML document named index.html that explains the
basics of HTML to a new developer at a middle-school student level.

The page should be friendly, clear, and self-contained. Include simple sections
that explain what HTML is, elements, tags, attributes, headings, paragraphs,
links, images, lists, and how a browser reads HTML. Use embedded CSS in a
<style> block so the page is readable and pleasant, but keep the design simple.
"""


def create_openai_agent(model: str = _DEFAULT_MODEL) -> Agent:
    """Create the Sandbox Agent HTML lesson generator."""
    from agents import Agent

    from .openai_tools import save_html_document_tool

    return Agent(
        name="HTML Lesson Page Builder",
        model=model,
        instructions=(
            "You are a careful web page builder. Use the provided tools to save "
            "exactly one HTML file. Do not finish until the tool call has succeeded."
        ),
        tools=[
            save_html_document_tool,
        ],
    )


def run_html_lesson_agent(model: str = _DEFAULT_MODEL) -> str:
    """Run the HTML lesson agent and return its final output."""
    from agents import Runner

    _SITE_DIRECTORY.mkdir(parents=True, exist_ok=True)
    result = Runner.run_sync(
        create_openai_agent(model),
        _AGENT_PROMPT,
        max_turns=10,
    )

    return str(result.final_output)
