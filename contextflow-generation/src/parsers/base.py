"""Base parser interface."""
from abc import ABC, abstractmethod
from typing import List, Dict, Any
from pathlib import Path

class BaseParser(ABC):
    """Abstract base class for all parsers."""

    @abstractmethod
    def can_parse(self, file_path: Path) -> bool:
        """Check if this parser can handle the file."""
        pass

    @abstractmethod
    def parse(self, file_path: Path) -> List[Dict[str, Any]]:
        """
        Parse file into normalized format.

        Returns list of dicts with:
        - timestamp: when this was created (if available)
        - content: the actual text content
        - source: where this came from
        - metadata: any additional info
        """
        pass

    def _read_file(self, file_path: Path) -> str:
        """Helper to read file contents."""
        return file_path.read_text(encoding='utf-8', errors='ignore')
