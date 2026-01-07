"""Prompt enhancement using Claude and retrieved context."""
import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()


class PromptEnhancer:
    def __init__(self):
        """Initialize Claude client."""
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY not found in .env")
        self.client = Anthropic(api_key=api_key)

    def classify_prompt(self, prompt):
        """Classify prompt into category."""
        system_prompt = """Classify the user's prompt into ONE of these categories:
- ideation
- explanation/learning
- research/exploration
- implementation
- suggestion

Output ONLY the category name, nothing else."""

        message = self.client.messages.create(
            model="claude-sonnet-4-5-20250929",
            max_tokens=50,
            system=system_prompt,
            messages=[{"role": "user", "content": prompt}]
        )
        return message.content[0].text.strip().lower()

    def get_enhancement_prompt(self, category):
        """Get category-specific enhancement instructions."""
        prompts = {
            "ideation": "Focus on creative exploration and brainstorming angles. Emphasize divergent thinking and possibilities.",
            "explanation/learning": """
make sure to use the most important context for the user's explanation perferences and learning preferences
questions that you should ask yourself: why do they learn? how do they best learn? how can you create a prompt that would best fit their learning needs?
do they have understanding that would apply here?
            """,
            "research/exploration": "Focus on thoroughness and specific domains to investigate. Emphasize methodological approaches.",
            "implementation": "Focus on technical specs, constraints, and preferences. Emphasize step-by-step requirements.",
            "suggestion": "Focus on preferences, past patterns, and decision criteria. Emphasize personalized recommendations."
        }
        return prompts.get(category, prompts["implementation"])

    def enhance(self, original_prompt, context_chunks):
        """Enhance prompt with relevant context."""
        if not context_chunks:
            return original_prompt

        # Classify prompt
        category = self.classify_prompt(original_prompt)

        print("classification: ", category)

        # Build context string
        context = "\n\n".join(context_chunks)

        # Get category-specific instructions
        category_instructions = self.get_enhancement_prompt(category)

        # Create enhancement prompt
        system_prompt = f"""
Your job is to take a user's original prompt and enrich it with relevant personal context to make it more specific and useful.

Category: {category}

Rules:
- Keep the core intent of the original prompt
- Output ONLY the enhanced prompt, nothing else
- THE ONLY CONTEXT YOU SHOULD BE ADDDING (very very important)
  - information about the goals / values / desires of the user
    - make sure to ALWAYS include how the user likes their llm responses
  - the user's current state (skills, knowledge, project state, mindsets, patterns)
- additional category specific instructions: {category_instructions}


"""
        user_message = f"""Original prompt: {original_prompt}

Relevant context about the user:
{context}

Enhanced prompt:"""

        message = self.client.messages.create(
            model="claude-sonnet-4-5-20250929",
            max_tokens=1024,
            system=system_prompt,
            messages=[{"role": "user", "content": user_message}]
        )

        return message.content[0].text.strip()
