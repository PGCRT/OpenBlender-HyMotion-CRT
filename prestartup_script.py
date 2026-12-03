"""OpenBlender-HyMotion-CRT startup banner."""

from __future__ import annotations

import glob
import os
import re
import sys

_FALLBACK_VERSION = "0.40.0"


def _detect_openblender_version() -> str:
    try:
        appdata = os.environ.get("APPDATA")
        if appdata:
            pattern = os.path.join(
                appdata,
                "Blender Foundation",
                "Blender",
                "*",
                "extensions",
                "user_default",
                "openblender",
                "blender_manifest.toml",
            )
            matches = sorted(glob.glob(pattern), reverse=True)
            for manifest in matches:
                with open(manifest, "r", encoding="utf-8", errors="ignore") as fh:
                    m = re.search(r'^version\s*=\s*"([^"]+)"', fh.read(), re.M)
                    if m:
                        return m.group(1).strip()
    except Exception:
        pass
    return _FALLBACK_VERSION


_ver = _detect_openblender_version()

print("", file=sys.stderr)
print("\033[36m" r"  ____  ___  _____  _____  __   _____  _____  _______ " "\033[0m", file=sys.stderr)
print("\033[36m" r" / __ \/ _ \/ __/ |/ / _ )/ /  / __/ |/ / _ \/ __/ _ \ " "\033[0m", file=sys.stderr)
print("\033[36m" r"/ /_/ / ___/ _//    / _  / /__/ _//    / // / _// , _/" "\033[0m", file=sys.stderr)
print("\033[36m" r"\____/_/  /___/_/|_/____/____/___/_/|_/____/___/_/|_|  " "\033[0m", file=sys.stderr)
print(f"                                               \033[93mv{_ver}\033[0m", file=sys.stderr)
print("", file=sys.stderr)
