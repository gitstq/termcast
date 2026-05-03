#!/usr/bin/env python3
"""
Terminal Recorder - Captures terminal sessions with timing and styling info.

Supports two modes:
1. Interactive recording (using pseudo-terminal)
2. Command recording (captures output of a specific command)
"""

import json
import os
import pty
import select
import struct
import fcntl
import termios
import signal
import subprocess
import sys
import time
from datetime import datetime


class TerminalRecorder:
    """Records terminal sessions to JSON format with timing metadata."""

    def __init__(self, output="session.cast", theme="monokai", cols=80, rows=24,
                 cursor_style="block", command=None):
        self.output = output
        self.theme = theme
        self.cols = cols
        self.rows = rows
        self.cursor_style = cursor_style
        self.command = command
        self.events = []
        self.start_time = None
        self._running = False
        self._master_fd = None
        self._child_pid = None

    def start(self):
        """Start recording a terminal session."""
        self.start_time = time.time()
        self._running = True

        if self.command:
            self._record_command()
        else:
            self._record_interactive()

        self._save()

    def stop(self):
        """Stop the current recording."""
        self._running = False
        if self._child_pid:
            try:
                os.kill(self._child_pid, signal.SIGTERM)
            except ProcessLookupError:
                pass

    def _record_interactive(self):
        """Record an interactive terminal session using pseudo-terminal."""
        print(f"🎬 TermCast Recording Started")
        print(f"   Theme: {self.theme} | Terminal: {self.cols}x{self.rows}")
        print(f"   Press Ctrl+D or Ctrl+C to stop\n")

        # Create pseudo-terminal
        master_fd, slave_fd = pty.openpty()

        # Set terminal size
        winsize = struct.pack("HHHH", self.rows, self.cols, 0, 0)
        fcntl.ioctl(slave_fd, termios.TIOCSWINSZ, winsize)

        pid = os.fork()
        if pid == 0:
            # Child process - run shell
            os.close(master_fd)
            os.setsid()
            fcntl.ioctl(slave_fd, termios.TIOCSCTTY, 0)
            os.dup2(slave_fd, 0)
            os.dup2(slave_fd, 1)
            os.dup2(slave_fd, 2)
            if slave_fd > 2:
                os.close(slave_fd)
            shell = os.environ.get("SHELL", "/bin/bash")
            os.execvp(shell, [shell])
        else:
            # Parent process - capture output
            self._child_pid = pid
            os.close(slave_fd)
            self._capture_pty(master_fd)
            os.close(master_fd)
            os.waitpid(pid, 0)

    def _record_command(self):
        """Record the output of a specific command."""
        print(f"🎬 TermCast Recording Command")
        print(f"   Command: {self.command}")
        print(f"   Theme: {self.theme} | Terminal: {self.cols}x{self.rows}\n")

        master_fd, slave_fd = pty.openpty()
        winsize = struct.pack("HHHH", self.rows, self.cols, 0, 0)
        fcntl.ioctl(slave_fd, termios.TIOCSWINSZ, winsize)

        pid = os.fork()
        if pid == 0:
            os.close(master_fd)
            os.setsid()
            fcntl.ioctl(slave_fd, termios.TIOCSCTTY, 0)
            os.dup2(slave_fd, 0)
            os.dup2(slave_fd, 1)
            os.dup2(slave_fd, 2)
            if slave_fd > 2:
                os.close(slave_fd)
            os.execvp("/bin/bash", ["/bin/bash", "-c", self.command])
        else:
            self._child_pid = pid
            os.close(slave_fd)
            self._capture_pty(master_fd)
            os.close(master_fd)
            os.waitpid(pid, 0)

    def _capture_pty(self, master_fd):
        """Capture output from pseudo-terminal master fd."""
        buf = b""
        while self._running:
            try:
                r, _, _ = select.select([master_fd, sys.stdin], [], [], 0.1)
            except (ValueError, OSError):
                break

            if sys.stdin in r:
                data = os.read(sys.stdin.fileno(), 1024)
                if not data:
                    break
                try:
                    os.write(master_fd, data)
                except OSError:
                    break

            if master_fd in r:
                try:
                    data = os.read(master_fd, 4096)
                    if not data:
                        break
                    elapsed = time.time() - self.start_time
                    self.events.append({
                        "type": "output",
                        "data": data.decode("utf-8", errors="replace"),
                        "time": round(elapsed, 4),
                    })
                except OSError:
                    break

    def _save(self):
        """Save recording to JSON file."""
        duration = time.time() - self.start_time if self.start_time else 0
        recording = {
            "version": 2,
            "width": self.cols,
            "height": self.rows,
            "theme": self.theme,
            "cursor_style": self.cursor_style,
            "timestamp": datetime.now().isoformat(),
            "duration": round(duration, 2),
            "events": self.events,
        }

        with open(self.output, "w", encoding="utf-8") as f:
            json.dump(recording, f, ensure_ascii=False, indent=2)

    @staticmethod
    def load(path):
        """Load a recording from a JSON file."""
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
