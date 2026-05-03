#!/usr/bin/env python3
"""
Terminal Player - Plays back recorded terminal sessions with timing.

Supports speed control, theme switching, and cursor animation.
"""

import json
import os
import sys
import time
from pathlib import Path


class TerminalPlayer:
    """Plays back recorded terminal sessions."""

    def __init__(self, input_file, speed=1.0, theme="monokai", cursor_style="block"):
        self.input_file = input_file
        self.speed = speed
        self.theme = theme
        self.cursor_style = cursor_style
        self.recording = None

    def play(self):
        """Play back the recording."""
        path = Path(self.input_file)
        if not path.exists():
            print(f"❌ Recording not found: {self.input_file}")
            sys.exit(1)

        with open(path, "r", encoding="utf-8") as f:
            self.recording = json.load(f)

        events = self.recording.get("events", [])
        if not events:
            print("❌ No events found in recording")
            sys.exit(1)

        width = self.recording.get("width", 80)
        height = self.recording.get("height", 24)
        duration = self.recording.get("duration", 0)

        print(f"▶️ Playing: {self.input_file}")
        print(f"   Theme: {self.theme} | Speed: {self.speed}x | Duration: {duration:.1f}s")
        print(f"   Terminal: {width}x{height}\n")

        # Hide cursor during playback
        sys.stdout.write("\033[?25l")
        sys.stdout.flush()

        try:
            prev_time = 0
            for event in events:
                if event.get("type") != "output":
                    continue

                # Calculate delay based on timing
                event_time = event.get("time", 0)
                delay = (event_time - prev_time) / self.speed
                if delay > 0:
                    time.sleep(delay)
                prev_time = event_time

                # Write output data
                data = event.get("data", "")
                sys.stdout.write(data)
                sys.stdout.flush()

        except KeyboardInterrupt:
            pass
        finally:
            # Show cursor again
            sys.stdout.write("\033[?25h")
            sys.stdout.write("\n\n⏹️ Playback finished.\n")
            sys.stdout.flush()
