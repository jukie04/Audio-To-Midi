#!/usr/bin/env python3
"""Entry point for SONIC//MIDI — Audio-to-MIDI Desktop Converter."""

from __future__ import annotations

import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication

from app import __app_name__, __version__
from app.theme import PLUGIN_STYLESHEET
from app.ui.main_window import MainWindow


def main() -> int:
    # Enable crisp HiDPI scaling across Windows & macOS displays
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )

    app = QApplication(sys.argv)
    app.setApplicationName(__app_name__)
    app.setApplicationVersion(__version__)
    app.setStyle("Fusion")
    app.setStyleSheet(PLUGIN_STYLESHEET)

    window = MainWindow()
    window.show()

    # Optional CLI argument: open & analyze an audio file immediately
    if len(sys.argv) > 1:
        window.load_and_analyze(sys.argv[1])

    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
