#!/usr/bin/env python3
"""
Theme Manager - Manages color themes for terminal recordings and exports.

Includes 10+ built-in themes inspired by popular terminal color schemes.
"""

import json
import os
from pathlib import Path


# Built-in theme definitions
BUILTIN_THEMES = {
    "monokai": {
        "name": "Monokai",
        "description": "Classic Monokai - warm dark theme with vibrant colors",
        "icon": "🎨",
        "background": "#272822",
        "foreground": "#f8f8f2",
        "cursor": "#f8f8f0",
        "selection": "#49483e",
        "black": "#272822",
        "red": "#f92672",
        "green": "#a6e22e",
        "yellow": "#f4bf75",
        "blue": "#66d9ef",
        "magenta": "#ae81ff",
        "cyan": "#a1efe4",
        "white": "#f8f8f2",
        "bright_black": "#75715e",
        "bright_red": "#f92672",
        "bright_green": "#a6e22e",
        "bright_yellow": "#f4bf75",
        "bright_blue": "#66d9ef",
        "bright_magenta": "#ae81ff",
        "bright_cyan": "#a1efe4",
        "bright_white": "#f9f8f5",
        "accent": "#a6e22e",
        "title_background": "#3e3d32",
        "title_foreground": "#f8f8f2",
    },
    "dracula": {
        "name": "Dracula",
        "description": "Dracula - popular dark theme with purple accents",
        "icon": "🧛",
        "background": "#282a36",
        "foreground": "#f8f8f2",
        "cursor": "#f8f8f2",
        "selection": "#44475a",
        "black": "#21222c",
        "red": "#ff5555",
        "green": "#50fa7b",
        "yellow": "#f1fa8c",
        "blue": "#bd93f9",
        "magenta": "#ff79c6",
        "cyan": "#8be9fd",
        "white": "#f8f8f2",
        "bright_black": "#6272a4",
        "bright_red": "#ff6e6e",
        "bright_green": "#69ff94",
        "bright_yellow": "#ffffa5",
        "bright_blue": "#d6acff",
        "bright_magenta": "#ff92df",
        "bright_cyan": "#a4ffff",
        "bright_white": "#ffffff",
        "accent": "#bd93f9",
        "title_background": "#44475a",
        "title_foreground": "#f8f8f2",
    },
    "catppuccin_mocha": {
        "name": "Catppuccin Mocha",
        "description": "Catppuccin Mocha - soothing dark theme with warm tones",
        "icon": "☕",
        "background": "#1e1e2e",
        "foreground": "#cdd6f4",
        "cursor": "#f5e0dc",
        "selection": "#585b70",
        "black": "#45475a",
        "red": "#f38ba8",
        "green": "#a6e3a1",
        "yellow": "#f9e2af",
        "blue": "#89b4fa",
        "magenta": "#f5c2e7",
        "cyan": "#94e2d5",
        "white": "#bac2de",
        "bright_black": "#585b70",
        "bright_red": "#f38ba8",
        "bright_green": "#a6e3a1",
        "bright_yellow": "#f9e2af",
        "bright_blue": "#89b4fa",
        "bright_magenta": "#f5c2e7",
        "bright_cyan": "#94e2d5",
        "bright_white": "#a6adc8",
        "accent": "#89b4fa",
        "title_background": "#313244",
        "title_foreground": "#cdd6f4",
    },
    "tokyo_night": {
        "name": "Tokyo Night",
        "description": "Tokyo Night - modern dark theme with blue-purple tones",
        "icon": "🌃",
        "background": "#1a1b26",
        "foreground": "#a9b1d6",
        "cursor": "#c0caf5",
        "selection": "#283457",
        "black": "#15161e",
        "red": "#f7768e",
        "green": "#9ece6a",
        "yellow": "#e0af68",
        "blue": "#7aa2f7",
        "magenta": "#bb9af7",
        "cyan": "#7dcfff",
        "white": "#a9b1d6",
        "bright_black": "#414868",
        "bright_red": "#f7768e",
        "bright_green": "#9ece6a",
        "bright_yellow": "#e0af68",
        "bright_blue": "#7aa2f7",
        "bright_magenta": "#bb9af7",
        "bright_cyan": "#7dcfff",
        "bright_white": "#c0caf5",
        "accent": "#7aa2f7",
        "title_background": "#24283b",
        "title_foreground": "#a9b1d6",
    },
    "nord": {
        "name": "Nord",
        "description": "Nord - arctic blue dark theme with muted colors",
        "icon": "❄️",
        "background": "#2e3440",
        "foreground": "#d8dee9",
        "cursor": "#d8dee9",
        "selection": "#434c5e",
        "black": "#3b4252",
        "red": "#bf616a",
        "green": "#a3be8c",
        "yellow": "#ebcb8b",
        "blue": "#81a1c1",
        "magenta": "#b48ead",
        "cyan": "#88c0d0",
        "white": "#e5e9f0",
        "bright_black": "#4c566a",
        "bright_red": "#bf616a",
        "bright_green": "#a3be8c",
        "bright_yellow": "#ebcb8b",
        "bright_blue": "#81a1c1",
        "bright_magenta": "#b48ead",
        "bright_cyan": "#8fbcbb",
        "bright_white": "#eceff4",
        "accent": "#88c0d0",
        "title_background": "#3b4252",
        "title_foreground": "#d8dee9",
    },
    "gruvbox_dark": {
        "name": "Gruvbox Dark",
        "description": "Gruvbox Dark - retro warm theme with earthy tones",
        "icon": "🍂",
        "background": "#282828",
        "foreground": "#ebdbb2",
        "cursor": "#ebdbb2",
        "selection": "#504945",
        "black": "#282828",
        "red": "#cc241d",
        "green": "#98971a",
        "yellow": "#d79921",
        "blue": "#458588",
        "magenta": "#b16286",
        "cyan": "#689d6a",
        "white": "#a89984",
        "bright_black": "#928374",
        "bright_red": "#fb4934",
        "bright_green": "#b8bb26",
        "bright_yellow": "#fabd2f",
        "bright_blue": "#83a598",
        "bright_magenta": "#d3869b",
        "bright_cyan": "#8ec07c",
        "bright_white": "#ebdbb2",
        "accent": "#fabd2f",
        "title_background": "#3c3836",
        "title_foreground": "#ebdbb2",
    },
    "solarized_dark": {
        "name": "Solarized Dark",
        "description": "Solarized Dark - precision colors for machines and people",
        "icon": "☀️",
        "background": "#002b36",
        "foreground": "#839496",
        "cursor": "#93a1a1",
        "selection": "#073642",
        "black": "#073642",
        "red": "#dc322f",
        "green": "#859900",
        "yellow": "#b58900",
        "blue": "#268bd2",
        "magenta": "#d33682",
        "cyan": "#2aa198",
        "white": "#eee8d5",
        "bright_black": "#002b36",
        "bright_red": "#cb4b16",
        "bright_green": "#586e75",
        "bright_yellow": "#657b83",
        "bright_blue": "#839496",
        "bright_magenta": "#6c71c4",
        "bright_cyan": "#93a1a1",
        "bright_white": "#fdf6e3",
        "accent": "#268bd2",
        "title_background": "#073642",
        "title_foreground": "#93a1a1",
    },
    "one_dark": {
        "name": "One Dark",
        "description": "One Dark - Atom's iconic dark theme",
        "icon": "🌙",
        "background": "#282c34",
        "foreground": "#abb2bf",
        "cursor": "#528bff",
        "selection": "#3e4451",
        "black": "#282c34",
        "red": "#e06c75",
        "green": "#98c379",
        "yellow": "#e5c07b",
        "blue": "#61afef",
        "magenta": "#c678dd",
        "cyan": "#56b6c2",
        "white": "#abb2bf",
        "bright_black": "#5c6370",
        "bright_red": "#e06c75",
        "bright_green": "#98c379",
        "bright_yellow": "#e5c07b",
        "bright_blue": "#61afef",
        "bright_magenta": "#c678dd",
        "bright_cyan": "#56b6c2",
        "bright_white": "#ffffff",
        "accent": "#61afef",
        "title_background": "#21252b",
        "title_foreground": "#abb2bf",
    },
    "github_dark": {
        "name": "GitHub Dark",
        "description": "GitHub Dark - clean dark theme matching GitHub's UI",
        "icon": "🐙",
        "background": "#0d1117",
        "foreground": "#c9d1d9",
        "cursor": "#c9d1d9",
        "selection": "#264f78",
        "black": "#484f58",
        "red": "#ff7b72",
        "green": "#3fb950",
        "yellow": "#d29922",
        "blue": "#58a6ff",
        "magenta": "#bc8cff",
        "cyan": "#39c5cf",
        "white": "#b1bac4",
        "bright_black": "#6e7681",
        "bright_red": "#ffa198",
        "bright_green": "#56d364",
        "bright_yellow": "#e3b341",
        "bright_blue": "#79c0ff",
        "bright_magenta": "#d2a8ff",
        "bright_cyan": "#56d4dd",
        "bright_white": "#f0f6fc",
        "accent": "#58a6ff",
        "title_background": "#161b22",
        "title_foreground": "#c9d1d9",
    },
    "light": {
        "name": "Light",
        "description": "Light - clean light theme for bright environments",
        "icon": "💡",
        "background": "#ffffff",
        "foreground": "#383a42",
        "cursor": "#526eff",
        "selection": "#e5e5e6",
        "black": "#383a42",
        "red": "#e45649",
        "green": "#50a14f",
        "yellow": "#c18401",
        "blue": "#4078f2",
        "magenta": "#a626a4",
        "cyan": "#0184bc",
        "white": "#a0a1a7",
        "bright_black": "#4f525e",
        "bright_red": "#e06c75",
        "bright_green": "#98c379",
        "bright_yellow": "#e5c07b",
        "bright_blue": "#4078f2",
        "bright_magenta": "#a626a4",
        "bright_cyan": "#0184bc",
        "bright_white": "#fafafa",
        "accent": "#4078f2",
        "title_background": "#f0f0f0",
        "title_foreground": "#383a42",
    },
}


class ThemeManager:
    """Manages color themes for TermCast."""

    def __init__(self, custom_theme_dir=None):
        self.themes = dict(BUILTIN_THEMES)
        self.custom_theme_dir = custom_theme_dir
        self._load_custom_themes()

    def _load_custom_themes(self):
        """Load custom themes from directory."""
        if not self.custom_theme_dir:
            return

        theme_dir = Path(self.custom_theme_dir)
        if not theme_dir.exists():
            return

        for f in theme_dir.glob("*.json"):
            try:
                with open(f, "r", encoding="utf-8") as fh:
                    theme = json.load(fh)
                name = theme.get("name", f.stem)
                self.themes[name] = theme
            except Exception:
                pass

    def get_theme(self, name):
        """Get a theme by name."""
        if name not in self.themes:
            print(f"⚠️  Theme '{name}' not found, using 'monokai'")
            return self.themes["monokai"]
        return self.themes[name]

    def list_themes(self):
        """List all available themes."""
        return self.themes

    def get_theme_names(self):
        """Get list of theme names."""
        return list(self.themes.keys())
