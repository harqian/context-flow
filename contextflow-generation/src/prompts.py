"""Prompt templates for pattern analysis."""

EXTRACTION_PROMPT = """Analyze this data and extract key themes, patterns, and insights.

Data:
{data}

Focus on:
- Recurring topics and interests
- Behavioral patterns and habits
- Communication style and thinking patterns
- Goals, concerns, and priorities
- How things change over time

Provide specific, evidence-based observations."""

SYNTHESIS_PROMPT = """Given these individual insights from various data sources, identify overarching patterns.

Insights:
{insights}

Synthesize into:
1. **Major Patterns**: What repeatedly appears?
2. **Behavioral Signatures**: How does this person act/think?
3. **Temporal Evolution**: How things change over time
4. **Meta-Insights**: Deeper understanding of the person

For each pattern, provide:
- Type (behavioral/thematic/temporal)
- Confidence (high/medium/low)
- Evidence (specific examples)
- Actionable insight

Be specific and data-driven."""
