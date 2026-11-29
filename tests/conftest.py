"""Pytest session configuration for headless Qt/OpenCV compatibility."""

from __future__ import annotations

import os


def pytest_configure() -> None:
    """Default to offscreen Qt in headless runs and prevent OpenCV Qt5 plugin bleed."""
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    plugin_path = os.environ.get("QT_QPA_PLATFORM_PLUGIN_PATH", "")
    if "cv2" in plugin_path:
        os.environ.pop("QT_QPA_PLATFORM_PLUGIN_PATH", None)
