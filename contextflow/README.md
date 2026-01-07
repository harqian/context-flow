# ContextFlow

A Python application that enhances your AI prompts with personal context using RAG (Retrieval-Augmented Generation).

## Problem
AI tools lack personal context, requiring you to constantly re-explain details every time you use them.

## Solution
ContextFlow automatically enriches your prompts with relevant context from your personal text files:
1. Highlight any prompt text
2. Press a keyboard shortcut (Ctrl+Cmd+Shift+S)
3. Get an enhanced prompt with relevant personal context injected

## How It Works

1. **Context Storage**: Your personal information is stored in text files and indexed in ChromaDB using vector embeddings
2. **Context Retrieval**: When you activate the shortcut, ChromaDB searches for the most relevant context chunks
3. **Prompt Enhancement**: Claude analyzes your original prompt and retrieved context to generate an enhanced version
4. **Seamless Insertion**: The enhanced prompt replaces your clipboard content, ready to paste

## Architecture

```
contextflow/
├── main.py                 # Entry point, coordinates all components
├── db_manager.py           # ChromaDB management (ingest, search)
├── prompt_enhancer.py      # LLM-based prompt enhancement
├── keyboard_handler.py     # Keyboard shortcuts & clipboard handling
├── requirements.txt        # Python dependencies
├── .env                    # API keys (not tracked in git)
└── data/
    ├── chroma_db/         # ChromaDB storage
    └── context_files/     # Your personal text files
```

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Create `.env` file with your Anthropic API key:
```
ANTHROPIC_API_KEY=your_key_here
```

3. Add your personal context files to `data/context_files/`

4. Run the application:
```bash
python main.py
```

## Usage

1. Place your personal information in text files under `data/context_files/`
2. Run `main.py` to start the application
3. Highlight any prompt text in any application
4. Press `Ctrl+Cmd+Shift+S`
5. The enhanced prompt is automatically pasted

## Example

**Original prompt** (highlighted):
```
Help me write an email to my team
```

**Enhanced prompt** (after shortcut):
```
Help me write an email to my team. Context: I'm working on a context-aware AI tool
called ContextFlow, focusing on seamless onboarding and better RAG implementation.
My communication style tends to be concise and direct. The team is in the Bay Area
and consists of ML/RAG engineers and app developers.
```

## Dependencies

- `chromadb` - Vector database for semantic search
- `pynput` - Keyboard event listening
- `pyperclip` - Clipboard operations
- `anthropic` - Claude API for prompt enhancement
- `python-dotenv` - Environment variable management

## Tech Stack

- **Vector DB**: ChromaDB (local, no server needed)
- **LLM**: Claude (Anthropic API)
- **Keyboard Handling**: pynput
- **Clipboard**: pyperclip
