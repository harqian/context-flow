"""Markdown report generation."""
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any

class ReportGenerator:
    """Generates markdown analysis reports."""

    def generate(
        self,
        synthesis: str,
        data_summary: Dict[str, Any],
        output_path: Path
    ) -> Path:
        """Create formatted markdown report."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        report = f"""# Context Analysis Report

**Generated**: {timestamp}
**Sources**: {', '.join(data_summary['sources'])}
**Total Items Analyzed**: {data_summary['total_items']}

---

## Analysis

{synthesis}

---

## Data Summary

- **File Types**: {', '.join(data_summary['file_types'])}
- **Total Content Chunks**: {data_summary['total_items']}
- **Sources**: {len(data_summary['sources'])} files

"""

        output_path.write_text(report, encoding='utf-8')
        return output_path

    def create_summary(self, data_chunks: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Create data summary statistics."""
        sources = list(set(d['source'] for d in data_chunks))
        types = list(set(d['metadata'].get('type', 'unknown') for d in data_chunks))

        return {
            'sources': sources,
            'file_types': types,
            'total_items': len(data_chunks)
        }
