"""Pytest session configuration for headless Qt/OpenCV compatibility."""

from __future__ import annotations

import os


def pytest_configure() -> None:
    """Lock Qt6 plugin path before cv2 can inject OpenCV's bundled Qt5 plugins."""
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    try:
        from PySide6.QtCore import QLibraryInfo

        plugins_path = QLibraryInfo.path(QLibraryInfo.LibraryPath.PluginsPath)
        if plugins_path:
            os.environ["QT_QPA_PLATFORM_PLUGIN_PATH"] = plugins_path
            os.environ["QT_PLUGIN_PATH"] = plugins_path
    except ImportError:
        pass
