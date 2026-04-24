from __future__ import annotations

import logging
import os
from pathlib import Path


LOGGER = logging.getLogger("digital_forensics_platform.runtime_env")
BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent
ENV_FILE_CANDIDATES = (
    PROJECT_DIR / ".env",
    PROJECT_DIR / ".env.local",
    BASE_DIR / ".env",
    BASE_DIR / ".env.local",
)

_LOADED = False
_LOADED_PATHS: list[str] = []


def _parse_env_line(line: str) -> tuple[str, str] | None:
    stripped = line.strip()
    if not stripped or stripped.startswith("#"):
        return None
    if stripped.startswith("export "):
        stripped = stripped[7:].strip()
    if "=" not in stripped:
        return None

    key, value = stripped.split("=", 1)
    key = key.strip()
    value = value.strip()
    if not key:
        return None

    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        value = value[1:-1]
    return key, value


def load_project_env(force: bool = False) -> list[str]:
    global _LOADED, _LOADED_PATHS

    if _LOADED and not force:
        return list(_LOADED_PATHS)

    loaded_paths: list[str] = []
    for env_path in ENV_FILE_CANDIDATES:
        if not env_path.exists() or not env_path.is_file():
            continue

        try:
            for raw_line in env_path.read_text(encoding="utf-8").splitlines():
                parsed = _parse_env_line(raw_line)
                if not parsed:
                    continue
                key, value = parsed
                os.environ.setdefault(key, value)
            loaded_paths.append(str(env_path))
        except OSError:
            LOGGER.exception("Could not read environment file: %s", env_path)

    _LOADED = True
    _LOADED_PATHS = loaded_paths
    return list(_LOADED_PATHS)


def get_loaded_env_paths() -> list[str]:
    return list(_LOADED_PATHS)
