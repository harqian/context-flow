"""Utility functions."""
from pathlib import Path
from typing import List

def collect_input_files(paths: List[str]) -> List[Path]:
    """Collect all input files from given paths."""
    files = []

    for path_str in paths:
        path = Path(path_str)

        if path.is_file():
            files.append(path)
        elif path.is_dir():
            # Recursively find all files
            files.extend([
                f for f in path.rglob('*')
                if f.is_file() and not f.name.startswith('.')
            ])

    return files

def format_size(num_bytes: int) -> str:
    """Format bytes into human-readable size."""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if num_bytes < 1024:
            return f"{num_bytes:.1f}{unit}"
        num_bytes /= 1024
    return f"{num_bytes:.1f}TB"
