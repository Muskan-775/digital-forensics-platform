from __future__ import annotations

import os
from pathlib import Path

import runtime_env


runtime_env.load_project_env()

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent
LEGACY_DATA_DIR = BASE_DIR


def _get_env_path(variable_name: str) -> str | None:
    value = (os.environ.get(variable_name) or "").strip()
    return value or None


def _resolve_data_root() -> Path:
    configured_path = _get_env_path("DFP_DATA_DIR") or _get_env_path("RAILWAY_VOLUME_MOUNT_PATH")
    if configured_path:
        return Path(configured_path).expanduser()
    return LEGACY_DATA_DIR


DATA_ROOT = _resolve_data_root()
USES_EXTERNAL_DATA_ROOT = DATA_ROOT != LEGACY_DATA_DIR


def _ensure_directory(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    return path


def resolve_data_file(relative_name: str, legacy_path: Path) -> Path:
    if not USES_EXTERNAL_DATA_ROOT:
        return legacy_path
    target = DATA_ROOT / relative_name
    _ensure_directory(target.parent)
    return target


def resolve_data_directory(relative_name: str, legacy_path: Path) -> Path:
    if not USES_EXTERNAL_DATA_ROOT:
        return legacy_path
    target = DATA_ROOT / relative_name
    return _ensure_directory(target)


DATABASE_PATH = resolve_data_file("forensics.db", BASE_DIR / "forensics.db")
ACCOUNT_DATA_DIR = resolve_data_directory("account_data", BASE_DIR / "account_data")
TOOL_CONFIG_PATH = resolve_data_file("tool_paths.json", BASE_DIR / "tool_paths.json")
