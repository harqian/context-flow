# ContextFlow Pattern Analysis Tool

Extract meaningful patterns from your personal data using AI-powered analysis.

## Overview

ContextFlow analyzes messages, emails, chat logs, reflections, and other text data to identify behavioral patterns, recurring themes, and insights about how you think, learn, and communicate.

## Features

- **Multi-source parsing**: Handles text files, JSON messages, LLM chat exports
- **Two-pass analysis**: Extract insights then synthesize patterns
- **Smart pattern detection**: Identifies behavioral, thematic, and temporal patterns
- **Markdown reports**: Clean, structured output with evidence and insights

## Setup

1. **Install dependencies**:
```bash
pip install -r requirements.txt
```

2. **Configure API key**:
```bash
cp .env.example .env
# Edit .env and add your Anthropic API key
```

3. **Create data directory** (optional):
```bash
mkdir data
# Add your files to data/
```

## Usage

```bash
python -m src.main <file1> [file2] [directory] ...
```

### Examples

**Analyze single file**:
```bash
python -m src.main data/reflections.txt
```

**Analyze multiple files**:
```bash
python -m src.main data/messages.json data/notes.txt data/chats.json
```

**Analyze entire directory**:
```bash
python -m src.main data/
```

## Supported Formats

- **Text files** (`.txt`, `.md`): Reflections, notes, journals
- **JSON messages**: Chat exports with `content`/`text`/`message` fields
- **LLM conversations**: JSON with `role`/`content` structure

## Output

Reports are saved to `output/analysis_TIMESTAMP.md` with:
- Executive summary
- Detected patterns with evidence
- Temporal analysis
- Actionable insights
- Data statistics

## Project Structure

```
contextflow-generation/
├── src/
│   ├── main.py           # CLI entry point
│   ├── config.py         # Configuration
│   ├── analyzer.py       # Claude API client
│   ├── generator.py      # Report generation
│   ├── prompts.py        # Analysis prompts
│   ├── utils.py          # Utilities
│   └── parsers/          # Data parsers
│       ├── base.py
│       ├── text.py
│       ├── messages.py
│       └── chats.py
├── output/               # Generated reports
├── requirements.txt
└── .env                  # API key (create from .env.example)
```

## Notes

- All source files are kept under 50 lines for maintainability
- First 50 data chunks are analyzed to avoid context limits
- Output directory is created automatically
