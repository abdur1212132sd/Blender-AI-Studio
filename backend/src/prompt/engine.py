import os
import json
from typing import Dict, Any
from jinja2 import Environment, FileSystemLoader, select_autoescape

from src.services.token_utils import count_tokens

# Load Jinja2 environment for template rendering
TEMPLATE_DIR = os.path.join(os.path.dirname(__file__), "templates")
env = Environment(
    loader=FileSystemLoader(TEMPLATE_DIR),
    autoescape=select_autoescape(["html", "xml"]),
    trim_blocks=True,
    lstrip_blocks=True,
)

class PromptEngine:
    """Dynamic Prompt Builder with context injection and token optimization.

    The engine loads Jinja2 templates and renders them with a merged context.
    It also provides a simple token count estimation to truncate if needed.
    """

    def __init__(self, template_name: str = "base_prompt.j2"):
        self.template_name = template_name
        self.template = env.get_template(template_name)

    def build_prompt(self, *contexts: Dict[str, Any], max_tokens: int = 4096) -> str:
        """Merge multiple context dictionaries and render the final prompt.

        Args:
            *contexts: Ordered contexts – later ones override earlier keys.
            max_tokens: Maximum token budget for the prompt.
        Returns:
            Rendered prompt string possibly truncated to fit token budget.
        """
        # Merge contexts – later overrides earlier
        merged: Dict[str, Any] = {}
        for ctx in contexts:
            if ctx:
                merged.update(ctx)

        # Render the template with merged context
        rendered = self.template.render(**merged)

        # Token optimization – simple count and truncate if needed
        token_count = count_tokens(rendered)
        if token_count > max_tokens:
            # Very naive truncation: cut off excess characters proportionally
            excess_ratio = max_tokens / token_count
            truncated_length = int(len(rendered) * excess_ratio)
            rendered = rendered[:truncated_length]
        return rendered

    def render_template(self, template_name: str, **context: Any) -> str:
        """Render a specific template without token budgeting."""
        tmpl = env.get_template(template_name)
        return tmpl.render(**context)
