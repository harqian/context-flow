#!/usr/bin/env python3
"""ContextFlow: Pattern analysis tool for personal data."""
import sys
from pathlib import Path
from datetime import datetime

from config import config
from parsers import get_parser
from analyzer import Analyzer
from generator import ReportGenerator
from utils import collect_input_files

def main():
    """Main entry point."""
    if len(sys.argv) < 2:
        print("Usage: python -m src.main <file1> [file2] [dir1] ...")
        print("Example: python -m src.main data/messages.json data/notes.txt")
        sys.exit(1)

    # Setup
    config.ensure_output_dir()
    input_paths = sys.argv[1:]

    print(f"🔍 ContextFlow Pattern Analysis")
    print(f"{'='*50}\n")

    # Collect and parse files
    print(f"📂 Collecting files...")
    files = collect_input_files(input_paths)
    print(f"   Found {len(files)} files\n")

    print(f"📖 Parsing data...")
    all_data = []
    for file in files:
        parser = get_parser(file)
        data = parser.parse(file)
        all_data.extend(data)
        print(f"   ✓ {file.name}: {len(data)} items")

    print(f"\n🧠 Analyzing with Claude...")
    analyzer = Analyzer()

    print(f"   Pass 1: Extracting insights...")
    insights = analyzer.extract_insights(all_data)

    print(f"   Pass 2: Synthesizing patterns...")
    synthesis = analyzer.synthesize_patterns(insights)

    # Generate report
    print(f"\n📝 Generating report...")
    generator = ReportGenerator()
    summary = generator.create_summary(all_data)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = config.output_dir / f"analysis_{timestamp}.md"
    generator.generate(synthesis, summary, output_file)

    print(f"\n✅ Complete! Report saved to: {output_file}")

if __name__ == "__main__":
    main()
