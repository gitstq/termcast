#!/usr/bin/env python3
"""
Exporters - Convert recordings to SVG, GIF, and Markdown formats.

Each exporter produces standalone output files that can be
shared, embedded in documentation, or used in presentations.
"""

import json
import html
import os
import sys
import time
from pathlib import Path

from themes import ThemeManager


class BaseExporter:
    """Base class for all exporters."""

    def __init__(self, input_file, output=None, theme="monokai"):
        self.input_file = input_file
        self.output = output
        self.theme_name = theme
        self.theme = ThemeManager().get_theme(theme)
        self.recording = None
        self._load()

    def _load(self):
        """Load the recording file."""
        path = Path(self.input_file)
        if not path.exists():
            print(f"❌ Recording not found: {self.input_file}")
            sys.exit(1)
        with open(path, "r", encoding="utf-8") as f:
            self.recording = json.load(f)

    def _get_plain_text(self):
        """Extract plain text from recording events."""
        text_parts = []
        for event in self.recording.get("events", []):
            if event.get("type") == "output":
                text_parts.append(event.get("data", ""))
        return "".join(text_parts)

    def _clean_text(self, text):
        """Remove ANSI escape sequences from text."""
        import re
        ansi_escape = re.compile(r"\x1b\[[0-9;]*[a-zA-Z]|\x1b\].*?\x07|\x1b\[.*?[mGKHJABCDEF]")
        return ansi_escape.sub("", text)

    def _get_output_path(self, default_ext):
        """Determine output file path."""
        if self.output:
            return self.output
        base = Path(self.input_file).stem
        return f"{base}.{default_ext}"

    def export(self):
        """Export the recording. Must be implemented by subclasses."""
        raise NotImplementedError


class SVGExporter(BaseExporter):
    """Export recording to SVG with syntax highlighting and styling."""

    def __init__(self, input_file, output=None, theme="monokai",
                 width=None, height=None, padding=16, title="TermCast Recording"):
        super().__init__(input_file, output, theme)
        self.custom_width = width
        self.custom_height = height
        self.padding = padding
        self.title = title

    def export(self):
        """Generate SVG output."""
        raw_text = self._get_plain_text()
        clean_text = self._clean_text(raw_text)
        lines = clean_text.split("\n")

        # Filter empty trailing lines
        while lines and not lines[-1].strip():
            lines.pop()

        if not lines:
            print("❌ No content to export")
            sys.exit(1)

        cols = self.recording.get("width", 80)
        char_width = 8
        char_height = 16
        line_height = 20

        svg_width = self.custom_width or (cols * char_width + self.padding * 2)
        svg_height = self.custom_height or (len(lines) * line_height + self.padding * 2 + 40)

        bg = self.theme.get("background", "#1e1e2e")
        fg = self.theme.get("foreground", "#cdd6f4")
        accent = self.theme.get("accent", "#89b4fa")
        title_bg = self.theme.get("title_background", "#313244")
        title_fg = self.theme.get("title_foreground", "#cdd6f4")

        # Build SVG
        svg_parts = []
        svg_parts.append(f'<?xml version="1.0" encoding="UTF-8"?>')
        svg_parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" '
                         f'width="{svg_width}" height="{svg_height}" '
                         f'viewBox="0 0 {svg_width} {svg_height}">')
        svg_parts.append(f'  <defs>')
        svg_parts.append(f'    <style>')
        svg_parts.append(f'      @import url("https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700");')
        svg_parts.append(f'      text {{ font-family: "JetBrains Mono", "Fira Code", "Cascadia Code", monospace; }}')
        svg_parts.append(f'    </style>')
        svg_parts.append(f'  </defs>')

        # Background with rounded corners
        svg_parts.append(f'  <rect width="{svg_width}" height="{svg_height}" '
                         f'rx="8" ry="8" fill="{bg}"/>')

        # Title bar
        title_bar_y = 0
        title_bar_h = 36
        svg_parts.append(f'  <rect width="{svg_width}" height="{title_bar_h}" '
                         f'rx="8" ry="8" fill="{title_bg}"/>')
        svg_parts.append(f'  <rect y="{title_bar_h - 8}" width="{svg_width}" height="8" fill="{title_bg}"/>')

        # Window buttons
        btn_y = title_bar_h // 2
        for i, color in enumerate(["#f38ba8", "#f9e2af", "#a6e3a1"]):
            cx = 20 + i * 20
            svg_parts.append(f'  <circle cx="{cx}" cy="{btn_y}" r="6" fill="{color}" opacity="0.8"/>')

        # Title text
        svg_parts.append(f'  <text x="{svg_width // 2}" y="{btn_y + 4}" '
                         f'text-anchor="middle" fill="{title_fg}" font-size="13" opacity="0.7">'
                         f'{html.escape(self.title)}</text>')

        # Terminal content
        text_y = self.padding + title_bar_h + line_height
        for i, line in enumerate(lines):
            escaped = html.escape(line)
            if not escaped.strip():
                text_y += line_height
                continue
            # Truncate long lines
            max_chars = (svg_width - self.padding * 2) // char_width
            if len(escaped) > max_chars:
                escaped = escaped[:max_chars] + "…"
            svg_parts.append(f'  <text x="{self.padding}" y="{text_y}" '
                             f'fill="{fg}" font-size="13">{escaped}</text>')
            text_y += line_height

        svg_parts.append('</svg>')

        output_path = self._get_output_path("svg")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write("\n".join(svg_parts))

        return output_path


class GIFExporter(BaseExporter):
    """Export recording to animated GIF using PIL/Pillow."""

    def __init__(self, input_file, output=None, theme="monokai",
                 fps=10, width=None, scale=1.0):
        super().__init__(input_file, output, theme)
        self.fps = fps
        self.custom_width = width
        self.scale = scale

    def export(self):
        """Generate animated GIF output."""
        try:
            from PIL import Image, ImageDraw, ImageFont
        except ImportError:
            print("⚠️  Pillow not installed. Install with: pip install Pillow")
            print("   Falling back to SVG export...")
            svg_exp = SVGExporter(self.input_file, self._get_output_path("svg"), self.theme_name)
            return svg_exp.export()

        raw_text = self._get_plain_text()
        clean_text = self._clean_text(raw_text)

        bg_color = self.theme.get("background", "#1e1e2e")
        fg_color = self.theme.get("foreground", "#cdd6f4")
        accent_color = self.theme.get("accent", "#89b4fa")

        # Parse events with timing to create frames
        events = self.recording.get("events", [])
        if not events:
            print("❌ No events found")
            sys.exit(1)

        cols = self.recording.get("width", 80)
        rows = self.recording.get("height", 24)
        char_w = int(7 * self.scale)
        char_h = int(14 * self.scale)
        pad = int(12 * self.scale)

        img_w = self.custom_width or (cols * char_w + pad * 2)
        img_h = rows * char_h + pad * 2 + int(36 * self.scale)

        # Try to load a monospace font
        font = None
        font_paths = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
            "/usr/share/fonts/TTF/DejaVuSansMono.ttf",
            "/usr/share/fonts/dejavu/DejaVuSansMono.ttf",
        ]
        for fp in font_paths:
            if os.path.exists(fp):
                try:
                    font = ImageFont.truetype(fp, int(12 * self.scale))
                    break
                except Exception:
                    pass
        if font is None:
            font = ImageFont.load_default()

        # Generate frames by simulating terminal output
        frames = []
        current_text = ""
        frame_interval = 1.0 / self.fps
        prev_time = 0
        next_frame_time = 0

        for event in events:
            if event.get("type") != "output":
                continue
            event_time = event.get("time", 0)
            data = event.get("data", "")

            # Generate frames for the time elapsed
            while next_frame_time < event_time:
                img = Image.new("RGB", (img_w, img_h), bg_color)
                draw = ImageDraw.Draw(img)

                # Title bar
                title_h = int(36 * self.scale)
                draw.rectangle([0, 0, img_w, title_h], fill=self.theme.get("title_background", "#313244"))
                for i, color in enumerate(["#f38ba8", "#f9e2af", "#a6e3a1"]):
                    cx = int(20 * self.scale) + i * int(20 * self.scale)
                    cy = title_h // 2
                    r = int(6 * self.scale)
                    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)

                # Terminal text
                clean = self._clean_text(current_text)
                y = pad + title_h
                for line in clean.split("\n"):
                    if y < img_h - pad:
                        draw.text((pad, y), line[:cols], fill=fg_color, font=font)
                    y += char_h

                frames.append(img)
                next_frame_time += frame_interval

            current_text += data

        # Add final frame
        if current_text:
            img = Image.new("RGB", (img_w, img_h), bg_color)
            draw = ImageDraw.Draw(img)
            title_h = int(36 * self.scale)
            draw.rectangle([0, 0, img_w, title_h], fill=self.theme.get("title_background", "#313244"))
            for i, color in enumerate(["#f38ba8", "#f9e2af", "#a6e3a1"]):
                cx = int(20 * self.scale) + i * int(20 * self.scale)
                cy = title_h // 2
                r = int(6 * self.scale)
                draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
            y = pad + title_h
            clean = self._clean_text(current_text)
            for line in clean.split("\n"):
                if y < img_h - pad:
                    draw.text((pad, y), line[:cols], fill=fg_color, font=font)
                y += char_h
            frames.append(img)

        if not frames:
            print("❌ No frames generated")
            sys.exit(1)

        # Save GIF
        output_path = self._get_output_path("gif")
        frames[0].save(
            output_path,
            save_all=True,
            append_images=frames[1:],
            duration=int(frame_interval * 1000),
            loop=0,
            optimize=True,
        )

        return output_path


class MarkdownExporter(BaseExporter):
    """Export recording to Markdown code block."""

    def __init__(self, input_file, output=None, theme="monokai", language="bash"):
        super().__init__(input_file, output, theme)
        self.language = language

    def export(self):
        """Generate Markdown output."""
        raw_text = self._get_plain_text()
        clean_text = self._clean_text(raw_text)

        # Remove trailing empty lines
        lines = clean_text.rstrip().split("\n")

        md_parts = []
        md_parts.append(f"<!-- Generated by TermCast v1.0.0 -->\n")
        md_parts.append(f"```{self.language}")
        md_parts.extend(lines)
        md_parts.append("```")

        output_path = self._get_output_path("md")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write("\n".join(md_parts))

        return output_path
