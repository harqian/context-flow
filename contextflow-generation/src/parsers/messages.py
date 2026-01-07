"""Parser for chat messages and conversations."""
import json
from pathlib import Path
from typing import List, Dict, Any
from .base import BaseParser

class MessageParser(BaseParser):
    """Parse message/chat exports (JSON format)."""

    def can_parse(self, file_path: Path) -> bool:
        """Handle JSON files that look like messages."""
        if file_path.suffix.lower() != '.json':
            return False
        try:
            data = json.loads(file_path.read_text())
            return isinstance(data, list) and all(
                'content' in item or 'text' in item or 'message' in item
                for item in data[:5]
            )
        except:
            return False

    def parse(self, file_path: Path) -> List[Dict[str, Any]]:
        """Parse JSON messages."""
        data = json.loads(self._read_file(file_path))

        results = []
        for item in data:
            content = item.get('content') or item.get('text') or item.get('message', '')
            results.append({
                'timestamp': item.get('timestamp') or item.get('date'),
                'content': content,
                'source': str(file_path.name),
                'metadata': {
                    'type': 'message',
                    'sender': item.get('sender') or item.get('from'),
                    'raw': item
                }
            })

        return results
