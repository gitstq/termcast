#!/usr/bin/env python3
"""
TermCast Test Suite - Unit tests for core functionality.
"""

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from themes import ThemeManager, BUILTIN_THEMES
from exporter import SVGExporter, MarkdownExporter


class TestThemeManager(unittest.TestCase):
    """Test theme management functionality."""

    def setUp(self):
        self.manager = ThemeManager()

    def test_list_themes(self):
        """Test that all built-in themes are loaded."""
        themes = self.manager.list_themes()
        self.assertGreater(len(themes), 8)

    def test_get_existing_theme(self):
        """Test retrieving an existing theme."""
        theme = self.manager.get_theme("monokai")
        self.assertEqual(theme["name"], "Monokai")
        self.assertIn("background", theme)
        self.assertIn("foreground", theme)

    def test_get_nonexistent_theme_fallback(self):
        """Test fallback to default theme for unknown name."""
        theme = self.manager.get_theme("nonexistent_theme_xyz")
        self.assertEqual(theme["name"], "Monokai")

    def test_all_themes_have_required_fields(self):
        """Test that all themes have required color fields."""
        required = ["background", "foreground", "cursor", "accent"]
        for name, theme in BUILTIN_THEMES.items():
            for field in required:
                self.assertIn(field, theme, f"Theme {name} missing {field}")

    def test_theme_colors_are_valid_hex(self):
        """Test that all theme colors are valid hex values."""
        import re
        hex_pattern = re.compile(r"^#[0-9a-fA-F]{6}$")
        for name, theme in BUILTIN_THEMES.items():
            for key, value in theme.items():
                if key in ("name", "description", "icon"):
                    continue
                if isinstance(value, str) and value.startswith("#"):
                    self.assertTrue(
                        hex_pattern.match(value),
                        f"Theme {name} has invalid color {key}={value}"
                    )


class TestSVGExporter(unittest.TestCase):
    """Test SVG export functionality."""

    def setUp(self):
        self.test_recording = {
            "version": 2,
            "width": 80,
            "height": 24,
            "theme": "monokai",
            "cursor_style": "block",
            "timestamp": "2026-01-01T00:00:00",
            "duration": 1.0,
            "events": [
                {"type": "output", "data": "Hello, World!\n", "time": 0.1},
                {"type": "output", "data": "TermCast is awesome!\n", "time": 0.5},
            ],
        }

    def test_svg_export_creates_file(self):
        """Test that SVG export creates a valid file."""
        with tempfile.NamedTemporaryFile(suffix=".cast", mode="w", delete=False) as f:
            json.dump(self.test_recording, f)
            temp_path = f.name

        try:
            with tempfile.NamedTemporaryFile(suffix=".svg", delete=False) as f:
                output_path = f.name

            exporter = SVGExporter(temp_path, output=output_path, theme="monokai")
            result = exporter.export()

            self.assertTrue(os.path.exists(result))
            self.assertTrue(os.path.getsize(result) > 0)

            with open(result, "r") as f:
                content = f.read()
            self.assertIn("<svg", content)
            self.assertIn("Hello, World!", content)
            self.assertIn("TermCast is awesome!", content)
        finally:
            os.unlink(temp_path)
            if os.path.exists(output_path):
                os.unlink(output_path)

    def test_svg_contains_window_controls(self):
        """Test that SVG includes window control buttons."""
        with tempfile.NamedTemporaryFile(suffix=".cast", mode="w", delete=False) as f:
            json.dump(self.test_recording, f)
            temp_path = f.name

        try:
            with tempfile.NamedTemporaryFile(suffix=".svg", delete=False) as f:
                output_path = f.name

            exporter = SVGExporter(temp_path, output=output_path, theme="dracula")
            result = exporter.export()

            with open(result, "r") as f:
                content = f.read()
            self.assertIn('fill="#f38ba8"', content)  # Red button
            self.assertIn('fill="#f9e2af"', content)  # Yellow button
            self.assertIn('fill="#a6e3a1"', content)  # Green button
        finally:
            os.unlink(temp_path)
            if os.path.exists(output_path):
                os.unlink(output_path)


class TestMarkdownExporter(unittest.TestCase):
    """Test Markdown export functionality."""

    def setUp(self):
        self.test_recording = {
            "version": 2,
            "width": 80,
            "height": 24,
            "theme": "monokai",
            "events": [
                {"type": "output", "data": "$ ls -la\n", "time": 0.1},
                {"type": "output", "data": "total 0\n", "time": 0.2},
            ],
        }

    def test_markdown_export_creates_file(self):
        """Test that Markdown export creates a valid file."""
        with tempfile.NamedTemporaryFile(suffix=".cast", mode="w", delete=False) as f:
            json.dump(self.test_recording, f)
            temp_path = f.name

        try:
            with tempfile.NamedTemporaryFile(suffix=".md", delete=False) as f:
                output_path = f.name

            exporter = MarkdownExporter(temp_path, output=output_path, theme="monokai")
            result = exporter.export()

            self.assertTrue(os.path.exists(result))
            with open(result, "r") as f:
                content = f.read()
            self.assertIn("```bash", content)
            self.assertIn("$ ls -la", content)
            self.assertIn("```", content)
        finally:
            os.unlink(temp_path)
            if os.path.exists(output_path):
                os.unlink(output_path)

    def test_markdown_custom_language(self):
        """Test Markdown export with custom language."""
        with tempfile.NamedTemporaryFile(suffix=".cast", mode="w", delete=False) as f:
            json.dump(self.test_recording, f)
            temp_path = f.name

        try:
            with tempfile.NamedTemporaryFile(suffix=".md", delete=False) as f:
                output_path = f.name

            exporter = MarkdownExporter(temp_path, output=output_path, language="python")
            result = exporter.export()

            with open(result, "r") as f:
                content = f.read()
            self.assertIn("```python", content)
        finally:
            os.unlink(temp_path)
            if os.path.exists(output_path):
                os.unlink(output_path)


class TestRecordingFormat(unittest.TestCase):
    """Test recording JSON format validity."""

    def test_recording_format(self):
        """Test that a valid recording has all required fields."""
        recording = {
            "version": 2,
            "width": 80,
            "height": 24,
            "theme": "monokai",
            "cursor_style": "block",
            "timestamp": "2026-01-01T00:00:00",
            "duration": 1.0,
            "events": [],
        }
        required_fields = ["version", "width", "height", "theme", "events"]
        for field in required_fields:
            self.assertIn(field, recording)

    def test_event_format(self):
        """Test that events have required fields."""
        event = {
            "type": "output",
            "data": "test",
            "time": 0.1,
        }
        self.assertIn("type", event)
        self.assertIn("data", event)
        self.assertIn("time", event)


if __name__ == "__main__":
    unittest.main()
