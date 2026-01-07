"""Parser modules for different data types."""
from .base import BaseParser
from .text import TextParser
from .messages import MessageParser
from .chats import ChatParser

# Registry of all available parsers
PARSERS = [
    TextParser(),
    MessageParser(),
    ChatParser(),
]

def get_parser(file_path):
    """Get appropriate parser for file."""
    for parser in PARSERS:
        if parser.can_parse(file_path):
            return parser
    return TextParser()  # Fallback to text parser
