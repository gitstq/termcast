#!/usr/bin/env python3
"""
Demo Engine - Runs YAML-driven demo scripts for automated terminal demos.

Supports typing effects, delays, commands, and multi-step scenarios.
"""

import json
import os
import sys
import time
import yaml
from datetime import datetime
from pathlib import Path


class DemoEngine:
    """Executes YAML demo scripts and produces recordings."""

    def __init__(self, script, output=None, theme="monokai", speed=1.0, export_format=None):
        self.script_path = script
        self.output = output or f"{Path(script).stem}.cast"
        self.theme = theme
        self.speed = speed
        self.export_format = export_format
        self.script = None
        self.events = []

    def run(self):
        """Execute the demo script."""
        self._load_script()
        self._execute()

        # Save recording
        recording = {
            "version": 2,
            "width": self.script.get("settings", {}).get("cols", 80),
            "height": self.script.get("settings", {}).get("rows", 24),
            "theme": self.theme,
            "cursor_style": self.script.get("settings", {}).get("cursor", "block"),
            "timestamp": datetime.now().isoformat(),
            "duration": round(self.events[-1]["time"] if self.events else 0, 2),
            "events": self.events,
        }

        with open(self.output, "w", encoding="utf-8") as f:
            json.dump(recording, f, ensure_ascii=False, indent=2)

        print(f"\n✅ Demo recording saved to: {self.output}")

        # Auto-export if requested
        if self.export_format:
            self._auto_export()

    def _load_script(self):
        """Load and validate the YAML demo script."""
        path = Path(self.script_path)
        if not path.exists():
            print(f"❌ Demo script not found: {self.script_path}")
            sys.exit(1)

        with open(path, "r", encoding="utf-8") as f:
            self.script = yaml.safe_load(f)

        # Validate required fields
        if "steps" not in self.script:
            print("❌ Demo script must contain 'steps' field")
            sys.exit(1)

        print(f"🎭 Running Demo: {self.script.get('title', 'Untitled')}")
        print(f"   Steps: {len(self.script['steps'])} | Speed: {self.speed}x\n")

    def _execute(self):
        """Execute all demo steps."""
        start_time = time.time()

        for i, step in enumerate(self.script["steps"]):
            step_type = step.get("type", "command")

            if step_type == "command":
                self._exec_command(step, start_time)
            elif step_type == "type":
                self._exec_type(step, start_time)
            elif step_type == "wait":
                self._exec_wait(step, start_time)
            elif step_type == "output":
                self._exec_output(step, start_time)
            elif step_type == "clear":
                self._exec_clear(start_time)
            elif step_type == "comment":
                self._exec_comment(step, start_time)
            else:
                print(f"⚠️  Unknown step type: {step_type}")

    def _exec_command(self, step, start_time):
        """Execute a shell command and capture output."""
        cmd = step.get("command", "")
        prompt = step.get("prompt", "$ ")
        show_command = step.get("show", True)

        if show_command:
            # Show the command with prompt
            elapsed = time.time() - start_time
            self.events.append({
                "type": "output",
                "data": f"{prompt}{cmd}\n",
                "time": round(elapsed, 4),
            })

        # Execute command
        try:
            result = os.popen(cmd).read()
            if result:
                elapsed = time.time() - start_time
                self.events.append({
                    "type": "output",
                    "data": result,
                    "time": round(elapsed, 4),
                })
        except Exception as e:
            elapsed = time.time() - start_time
            self.events.append({
                "type": "output",
                "data": f"Error: {e}\n",
                "time": round(elapsed, 4),
            })

        # Delay after command
        delay = step.get("delay", 0.5) / self.speed
        time.sleep(delay)

    def _exec_type(self, step, start_time):
        """Simulate typing text character by character."""
        text = step.get("text", "")
        prompt = step.get("prompt", "$ ")
        char_delay = step.get("char_delay", 0.03) / self.speed

        # Type prompt
        elapsed = time.time() - start_time
        self.events.append({
            "type": "output",
            "data": prompt,
            "time": round(elapsed, 4),
        })

        # Type text character by character
        for char in text:
            time.sleep(char_delay)
            elapsed = time.time() - start_time
            self.events.append({
                "type": "output",
                "data": char,
                "time": round(elapsed, 4),
            })

        # Enter key
        time.sleep(0.1 / self.speed)
        elapsed = time.time() - start_time
        self.events.append({
            "type": "output",
            "data": "\n",
            "time": round(elapsed, 4),
        })

    def _exec_wait(self, step, start_time):
        """Wait for a specified duration."""
        duration = step.get("duration", 1.0) / self.speed
        time.sleep(duration)

    def _exec_output(self, step, start_time):
        """Output static text."""
        text = step.get("text", "")
        if text:
            elapsed = time.time() - start_time
            self.events.append({
                "type": "output",
                "data": f"{text}\n",
                "time": round(elapsed, 4),
            })
            delay = step.get("delay", 0.3) / self.speed
            time.sleep(delay)

    def _exec_clear(self, start_time):
        """Simulate terminal clear."""
        elapsed = time.time() - start_time
        self.events.append({
            "type": "output",
            "data": "\033[2J\033[H",
            "time": round(elapsed, 4),
        })
        time.sleep(0.2 / self.speed)

    def _exec_comment(self, step, start_time):
        """Output a comment line (styled differently)."""
        text = step.get("text", "")
        style = step.get("style", "#")
        if text:
            elapsed = time.time() - start_time
            self.events.append({
                "type": "output",
                "data": f"{style} {text}\n",
                "time": round(elapsed, 4),
            })
            delay = step.get("delay", 0.3) / self.speed
            time.sleep(delay)

    def _auto_export(self):
        """Auto-export the recording after demo."""
        try:
            if self.export_format == "svg":
                from exporter import SVGExporter
                exp = SVGExporter(self.output, theme=self.theme)
                result = exp.export()
                print(f"📦 Auto-exported SVG: {result}")
            elif self.export_format == "gif":
                from exporter import GIFExporter
                exp = GIFExporter(self.output, theme=self.theme)
                result = exp.export()
                print(f"📦 Auto-exported GIF: {result}")
            elif self.export_format == "md":
                from exporter import MarkdownExporter
                exp = MarkdownExporter(self.output, theme=self.theme)
                result = exp.export()
                print(f"📦 Auto-exported Markdown: {result}")
        except Exception as e:
            print(f"⚠️  Auto-export failed: {e}")
