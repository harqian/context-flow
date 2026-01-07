"""Claude API interaction for pattern analysis."""
import anthropic
from typing import List, Dict, Any
from .config import config
from .prompts import EXTRACTION_PROMPT, SYNTHESIS_PROMPT

class Analyzer:
    """Handles AI-powered pattern analysis."""

    def __init__(self):
        config.validate()
        self.client = anthropic.Anthropic(api_key=config.api_key)

    def _call_claude(self, prompt: str) -> str:
        """Make API call to Claude."""
        message = self.client.messages.create(
            model=config.model,
            max_tokens=config.max_tokens,
            messages=[{"role": "user", "content": prompt}]
        )
        return message.content[0].text

    def extract_insights(self, data_chunks: List[Dict[str, Any]]) -> str:
        """Extract insights from parsed data (pass 1)."""
        # Combine data into text format
        data_text = "\n\n---\n\n".join([
            f"Source: {d['source']}\n"
            f"Content: {d['content']}"
            for d in data_chunks[:50]  # Limit to prevent context overflow
        ])

        prompt = EXTRACTION_PROMPT.format(data=data_text)
        return self._call_claude(prompt)

    def synthesize_patterns(self, insights: str) -> str:
        """Synthesize patterns from insights (pass 2)."""
        prompt = SYNTHESIS_PROMPT.format(insights=insights)
        return self._call_claude(prompt)
