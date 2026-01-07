"""Keyboard shortcut listener and clipboard handler."""
import pyperclip
from pynput import keyboard


class KeyboardHandler:
    def __init__(self, on_shortcut_callback):
        """
        Initialize keyboard listener.

        Args:
            on_shortcut_callback: Function to call when shortcut is pressed
        """
        self.on_shortcut_callback = on_shortcut_callback
        self.current_keys = set()
        self.triggered = False

    def on_press(self, key):
        """Handle key press events."""
        self.current_keys.add(key)

        # Check for Ctrl+Cmd+Shift+S
        if self._check_shortcut() and not self.triggered:
            self.triggered = True
            self.trigger_enhancement()

    def on_release(self, key):
        """Handle key release events."""
        try:
            self.current_keys.remove(key)
        except KeyError:
            pass

        # Reset trigger flag when any key is released
        if not self._check_shortcut():
            self.triggered = False

    def _check_shortcut(self):
        """Check if the shortcut combination is pressed."""
        # Require Ctrl + Cmd + Shift + S
        ctrl_pressed = (keyboard.Key.ctrl_l in self.current_keys or
                       keyboard.Key.ctrl_r in self.current_keys)
        cmd_pressed = keyboard.Key.cmd in self.current_keys
        shift_pressed = (keyboard.Key.shift in self.current_keys or
                        keyboard.Key.shift_r in self.current_keys)

        try:
            s_pressed = keyboard.KeyCode.from_char('s') in self.current_keys
        except:
            s_pressed = False

        return ctrl_pressed and cmd_pressed and shift_pressed and s_pressed

    def trigger_enhancement(self):
        """Get clipboard content and trigger enhancement."""
        self.on_shortcut_callback()

    def start(self):
        """Start listening for keyboard events."""
        with keyboard.Listener(
            on_press=self.on_press,
            on_release=self.on_release
        ) as listener:
            print("Listening for Ctrl+Cmd+Shift+S...")
            listener.join()
