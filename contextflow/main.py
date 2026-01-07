"""Main application - ContextFlow prompt enhancer."""
import os
os.environ["TOKENIZERS_PARALLELISM"] = "false"

import sys
import time
import pyperclip
from pynput.keyboard import Controller, Key
from db_manager import ContextDB
from prompt_enhancer import PromptEnhancer
from keyboard_handler import KeyboardHandler


class ContextFlow:
    def __init__(self):
        """Initialize ContextFlow application."""
        print("Initializing ContextFlow...")

        # Initialize components
        self.db = ContextDB()
        self.enhancer = PromptEnhancer()
        self.keyboard = KeyboardHandler(self.enhance_prompt)
        self.kb_controller = Controller()

        print("Done!")

        # Ingest context files on startup
        print("Ingesting context files...")
        self.db.ingest_files()
        print("Done!")

    def enhance_prompt(self):
        """
        Main enhancement workflow.

        Args:
            original_prompt: The original prompt text from clipboard
        """
        original_clipboard_content = pyperclip.paste()

        print(original_clipboard_content)

        time.sleep(0.1)

        with self.kb_controller.pressed(Key.cmd):
            self.kb_controller.press('c')
            self.kb_controller.release('c')

        time.sleep(0.1)

        original_prompt = pyperclip.paste()

        print(f"\n🔍 input: {original_prompt[:50]}... ({len(original_prompt)})")

        # Search for relevant context
        context_chunks = self.db.search(original_prompt)

        # Enhance prompt
        enhanced = self.enhancer.enhance(original_prompt, context_chunks)

        # Update clipboard
        pyperclip.copy(enhanced)
        print(f"📋 enhanced prompt preview: {enhanced[:100]}... ({len(enhanced[:100])})")

        # Auto-paste
        time.sleep(0.1)  # Brief delay to ensure clipboard is updated
        with self.kb_controller.pressed(Key.cmd):
            self.kb_controller.press('v')
            self.kb_controller.release('v')
        print(f"✅ Pasted!")
        time.sleep(0.1)

        pyperclip.copy(original_clipboard_content)

    def run(self):
        """Start the application."""
        print("\n✅ ContextFlow ready!")
        print("Press Ctrl+Cmd+Shift+S to enhance highlighted text\n")
        self.keyboard.start()


if __name__ == "__main__":
    try:
        app = ContextFlow()
        app.run()
    except KeyboardInterrupt:
        print("\n\n👋 ContextFlow stopped")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)
