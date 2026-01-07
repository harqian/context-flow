"""Parser for LLM chat conversations."""
import json
from pathlib import Path
from typing import List, Dict, Any
from .base import BaseParser

class ChatParser(BaseParser):
    """Parse LLM conversation exports."""

    def can_parse(self, file_path: Path) -> bool:
        """Handle JSON with role/content structure."""
        if file_path.suffix.lower() != '.json':
            return False
        try:
            data = json.loads(file_path.read_text())
            # Check for LLM chat format
            if isinstance(data, list):
                return any('role' in item and 'content' in item for item in data[:3])
            return 'messages' in data or 'conversation' in data
        except:
            return False

    def parse(self, file_path: Path) -> List[Dict[str, Any]]:
        """Parse LLM chat history."""
        data = json.loads(self._read_file(file_path))

        # Extract messages array
        messages = data if isinstance(data, list) else data.get('messages', [])

        return [{
            'timestamp': msg.get('timestamp'),
            'content': f"[{msg.get('role', 'unknown')}]: {msg.get('content', '')}",
            'source': str(file_path.name),
            'metadata': {
                'type': 'llm_chat',
                'role': msg.get('role'),
                'model': msg.get('model')
            }
        } for msg in messages]
