#!/usr/bin/env python3
"""
TermCast - Lightweight Terminal Recording & Demo Engine

A zero-dependency CLI tool for recording terminal sessions,
creating YAML-driven automated demos, and exporting to
SVG, GIF, and Markdown code blocks.
"""

import argparse
import json
import os
import signal
import sys
import time
import yaml
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from recorder import TerminalRecorder
from player import TerminalPlayer
from exporter import SVGExporter, GIFExporter, MarkdownExporter
from demo_engine import DemoEngine
from themes import ThemeManager


def cmd_record(args):
    """Record a terminal session interactively."""
    recorder = TerminalRecorder(
        output=args.output,
        theme=args.theme,
        cols=args.cols,
        rows=args.rows,
        cursor_style=args.cursor,
        command=args.command,
    )
    signal.signal(signal.SIGINT, lambda s, f: recorder.stop())
    signal.signal(signal.SIGTERM, lambda s, f: recorder.stop())
    recorder.start()
    print(f"\n✅ Recording saved to: {args.output}")


def cmd_play(args):
    """Play back a recorded session."""
    player = TerminalPlayer(
        input_file=args.input,
        speed=args.speed,
        theme=args.theme,
        cursor_style=args.cursor,
    )
    player.play()


def cmd_export(args):
    """Export a recording to various formats."""
    if args.format == "svg":
        exporter = SVGExporter(
            input_file=args.input,
            output=args.output,
            theme=args.theme,
            width=args.width,
            height=args.height,
            padding=args.padding,
            title=args.title,
        )
    elif args.format == "gif":
        exporter = GIFExporter(
            input_file=args.input,
            output=args.output,
            theme=args.theme,
            fps=args.fps,
            width=args.width,
            scale=args.scale,
        )
    elif args.format == "markdown":
        exporter = MarkdownExporter(
            input_file=args.input,
            output=args.output,
            theme=args.theme,
            language=args.language,
        )
    else:
        print(f"❌ Unsupported format: {args.format}")
        sys.exit(1)

    result = exporter.export()
    print(f"✅ Exported to: {result}")


def cmd_demo(args):
    """Run a YAML-driven demo script."""
    engine = DemoEngine(
        script=args.script,
        output=args.output,
        theme=args.theme,
        speed=args.speed,
        export_format=args.export,
    )
    engine.run()


def cmd_list_themes(args):
    """List all available themes."""
    manager = ThemeManager()
    themes = manager.list_themes()
    print("\n🎨 Available Themes:\n")
    for name, info in themes.items():
        print(f"  {info.get('icon', '🎨')} {name}")
        print(f"     {info.get('description', '')}")
        print()


def cmd_info(args):
    """Show info about a recording file."""
    path = Path(args.input)
    if not path.exists():
        print(f"❌ File not found: {args.input}")
        sys.exit(1)

    with open(path, "r") as f:
        if path.suffix in (".yaml", ".yml"):
            data = yaml.safe_load(f)
            print(f"\n📋 Demo Script: {args.input}")
            print(f"   Title: {data.get('title', 'N/A')}")
            print(f"   Description: {data.get('description', 'N/A')}")
            print(f"   Steps: {len(data.get('steps', []))}")
        else:
            data = json.load(f)
            print(f"\n📋 Recording Info: {args.input}")
            print(f"   Version: {data.get('version', 'N/A')}")
            print(f"   Theme: {data.get('theme', 'default')}")
            print(f"   Terminal: {data.get('width', '?')}x{data.get('height', '?')}")
            print(f"   Events: {len(data.get('events', []))}")
            duration = data.get("duration", 0)
            print(f"   Duration: {duration:.1f}s")


def main():
    parser = argparse.ArgumentParser(
        prog="termcast",
        description="🎬 TermCast - Lightweight Terminal Recording & Demo Engine",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  termcast record -o session.cast          Start interactive recording
  termcast record -o demo.cast -c "ls -la" Record a specific command
  termcast play session.cast               Play back a recording
  termcast export session.cast -f svg      Export to SVG
  termcast export session.cast -f gif      Export to animated GIF
  termcast export session.cast -f md       Export to Markdown code block
  termcast demo script.yaml                Run a YAML demo script
  termcast themes                         List available themes
  termcast info session.cast               Show recording info
        """,
    )

    parser.add_argument("-v", "--version", action="version", version=f"%(prog)s {__import__('src').__version__}")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # record command
    rec = subparsers.add_parser("record", help="📹 Record a terminal session", aliases=["rec"])
    rec.add_argument("-o", "--output", default="session.cast", help="Output file path (default: session.cast)")
    rec.add_argument("-t", "--theme", default="monokai", help="Color theme (default: monokai)")
    rec.add_argument("--cols", type=int, default=80, help="Terminal columns (default: 80)")
    rec.add_argument("--rows", type=int, default=24, help="Terminal rows (default: 24)")
    rec.add_argument("--cursor", default="block", choices=["block", "line", "underline"], help="Cursor style")
    rec.add_argument("-c", "--command", default=None, help="Command to record (instead of interactive)")

    # play command
    play = subparsers.add_parser("play", help="▶️ Play back a recording")
    play.add_argument("input", help="Recording file to play")
    play.add_argument("-s", "--speed", type=float, default=1.0, help="Playback speed multiplier")
    play.add_argument("-t", "--theme", default="monokai", help="Color theme")

    # export command
    exp = subparsers.add_parser("export", help="📦 Export recording to various formats")
    exp.add_argument("input", help="Recording file to export")
    exp.add_argument("-f", "--format", required=True, choices=["svg", "gif", "markdown", "md"],
                     help="Export format")
    exp.add_argument("-o", "--output", default=None, help="Output file path")
    exp.add_argument("-t", "--theme", default="monokai", help="Color theme")
    exp.add_argument("--width", type=int, default=None, help="Output width")
    exp.add_argument("--height", type=int, default=None, help="Output height")
    exp.add_argument("--padding", type=int, default=16, help="SVG padding")
    exp.add_argument("--title", default="TermCast Recording", help="SVG title")
    exp.add_argument("--fps", type=int, default=10, help="GIF frame rate")
    exp.add_argument("--scale", type=float, default=1.0, help="GIF scale factor")
    exp.add_argument("--language", default="bash", help="Markdown code block language")

    # demo command
    demo = subparsers.add_parser("demo", help="🎭 Run a YAML demo script")
    demo.add_argument("script", help="YAML demo script file")
    demo.add_argument("-o", "--output", default=None, help="Output recording file")
    demo.add_argument("-t", "--theme", default="monokai", help="Color theme")
    demo.add_argument("-s", "--speed", type=float, default=1.0, help="Playback speed")
    demo.add_argument("--export", choices=["svg", "gif", "md"], default=None, help="Auto-export after demo")

    # themes command
    subparsers.add_parser("themes", help="🎨 List available themes")

    # info command
    info = subparsers.add_parser("info", help="ℹ️ Show recording info")
    info.add_argument("input", help="Recording or script file")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(0)

    cmd_map = {
        "record": cmd_record,
        "rec": cmd_record,
        "play": cmd_play,
        "export": cmd_export,
        "demo": cmd_demo,
        "themes": cmd_list_themes,
        "info": cmd_info,
    }

    handler = cmd_map.get(args.command)
    if handler:
        handler(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
