"""Generic text parser for reflections and notes."""
from pathlib import Path
from typing import List, Dict, Any
from .base import BaseParser

class TextParser(BaseParser):
    """Parse plain text files, markdown, reflections."""

    def can_parse(self, file_path: Path) -> bool:
        """Handle .txt, .md files."""
        return file_path.suffix.lower() in ['.txt', '.md']

    def parse(self, file_path: Path) -> List[Dict[str, Any]]:
        """Parse text file into chunks."""
        content = self._read_file(file_path)

        # Split by double newlines for paragraph-level chunks
        chunks = [c.strip() for c in content.split('\n\n') if c.strip()]

        return [{
            'timestamp': None,
            'content': chunk,
            'source': str(file_path.name),
            'metadata': {
                'type': 'text',
                'file': str(file_path)
            }
        } for chunk in chunks]
