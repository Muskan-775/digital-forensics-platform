import ctypes
import time
from pathlib import Path
from typing import Any

import tools_integration


USER32 = ctypes.windll.user32
SHOW_RESTORE = 9
BROWSER_CANDIDATES = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
]


def _visible_window_for_pid(process_id: int, timeout_seconds: int = 30) -> int | None:
    deadline = time.time() + timeout_seconds

    while time.time() < deadline:
        matched_window = {"hwnd": None}

        @ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)
        def _callback(hwnd: int, _lparam: int) -> bool:
            if not USER32.IsWindowVisible(hwnd):
                return True
            pid = ctypes.c_ulong()
            USER32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
            if pid.value != process_id:
                return True
            title_length = USER32.GetWindowTextLengthW(hwnd)
            if title_length <= 0:
                return True
            matched_window["hwnd"] = hwnd
            return False

        USER32.EnumWindows(_callback, 0)
        if matched_window["hwnd"]:
            return int(matched_window["hwnd"])
        time.sleep(0.5)

    return None


def _move_window(hwnd: int, x: int, y: int, width: int, height: int) -> bool:
    USER32.ShowWindow(hwnd, SHOW_RESTORE)
    return bool(USER32.MoveWindow(hwnd, x, y, width, height, True))


def _launch_process(command: list[str]) -> dict[str, Any]:
    result = tools_integration.spawn_gui_process(command)
    if not result.success:
        raise RuntimeError(result.error or "GUI process launch failed")
    return {
        "pid": result.pid,
        "elevated": result.elevated,
    }


def _resolve_browser_path() -> str | None:
    for candidate in BROWSER_CANDIDATES:
        if Path(candidate).exists():
            return candidate
    return None


def _launch_workspace(
    base_url: str,
    autopsy_import_file: str | None = None,
    wireshark_file: str | None = None,
    osforensics_file: str | None = None,
    include_autopsy: bool = True,
    include_wireshark: bool = True,
    include_osforensics: bool = False,
) -> dict[str, Any]:
    statuses = tools_integration.get_tool_statuses()
    autopsy_path = statuses.get("autopsy", {}).get("path")
    wireshark_path = statuses.get("wireshark", {}).get("path")
    osforensics_path = statuses.get("osforensics", {}).get("path")
    browser_path = _resolve_browser_path()

    if include_autopsy and not autopsy_path:
        return {
            "status": "error",
            "message": "Autopsy executable not found for native workspace launch",
        }
    if include_wireshark and not wireshark_path:
        return {
            "status": "error",
            "message": "Wireshark executable not found for native workspace launch",
        }
    if include_osforensics and not osforensics_path:
        return {
            "status": "error",
            "message": "OSForensics executable not found for native workspace launch",
        }

    launched: dict[str, Any] = {}

    if browser_path:
        browser_process = _launch_process([browser_path, "--new-window", base_url])
        launched["browser"] = {
            "pid": browser_process["pid"],
            "elevated": browser_process["elevated"],
            "path": browser_path,
            "url": base_url,
        }

    if include_autopsy:
        autopsy_process = _launch_process([autopsy_path])
        launched["autopsy"] = {
            "pid": autopsy_process["pid"],
            "elevated": autopsy_process["elevated"],
            "path": autopsy_path,
            "import_file": autopsy_import_file,
        }

    if include_wireshark:
        wireshark_command = [wireshark_path]
        if wireshark_file:
            wireshark_command.append(wireshark_file)
        wireshark_process = _launch_process(wireshark_command)
        launched["wireshark"] = {
            "pid": wireshark_process["pid"],
            "elevated": wireshark_process["elevated"],
            "path": wireshark_path,
            "opened_file": wireshark_file,
        }

    if include_osforensics:
        osforensics_process = _launch_process([osforensics_path])
        launched["osforensics"] = {
            "pid": osforensics_process["pid"],
            "elevated": osforensics_process["elevated"],
            "path": osforensics_path,
            "import_file": osforensics_file,
        }

    screen_width = USER32.GetSystemMetrics(0)
    screen_height = USER32.GetSystemMetrics(1)
    top_margin = 40
    usable_height = max(screen_height - top_margin - 80, 700)

    browser_width = int(screen_width * 0.34) if "browser" in launched else 0
    tools_area_x = browser_width if "browser" in launched else 0
    tools_area_width = screen_width - tools_area_x
    tool_window_names = [name for name in ("autopsy", "wireshark", "osforensics") if name in launched]
    per_tool_width = int(tools_area_width / max(len(tool_window_names), 1))

    if "browser" in launched:
        browser_pid = launched["browser"].get("pid")
        browser_window = _visible_window_for_pid(browser_pid, timeout_seconds=20) if browser_pid else None
        if browser_window:
            launched["browser"]["window_attached"] = _move_window(browser_window, 0, top_margin, browser_width, usable_height)
        else:
            launched["browser"]["window_attached"] = False

    for index, window_name in enumerate(tool_window_names):
        timeout_seconds = 30 if window_name in {"autopsy", "osforensics"} else 20
        tool_pid = launched[window_name].get("pid")
        tool_window = _visible_window_for_pid(tool_pid, timeout_seconds=timeout_seconds) if tool_pid else None
        tool_x = tools_area_x + (index * per_tool_width)
        tool_width = per_tool_width if index < len(tool_window_names) - 1 else screen_width - tool_x
        if tool_window:
            launched[window_name]["window_attached"] = _move_window(
                tool_window,
                tool_x,
                top_margin,
                tool_width,
                usable_height,
            )
        else:
            launched[window_name]["window_attached"] = False

    elevated_windows = [name for name, metadata in launched.items() if metadata.get("elevated")]

    return {
        "status": "success",
        "tool": "native_workspace",
        "data": {
            "message": (
                "Native workspace launched with the requested forensic GUI windows."
                if not elevated_windows
                else "Native workspace launch requested. Approve any Windows elevation prompts for the requested forensic tools."
            ),
            "elevated_windows": elevated_windows,
            "layout": " + ".join(["browser"] * (1 if "browser" in launched else 0) + tool_window_names),
            "windows": launched,
            "screen": {
                "width": screen_width,
                "height": screen_height,
            },
        },
    }


def launch_autopsy_workspace(base_url: str, autopsy_import_file: str | None = None) -> dict[str, Any]:
    return _launch_workspace(
        base_url=base_url,
        autopsy_import_file=autopsy_import_file,
        include_autopsy=True,
        include_wireshark=False,
    )


def launch_osforensics_workspace(base_url: str, osforensics_file: str | None = None) -> dict[str, Any]:
    return _launch_workspace(
        base_url=base_url,
        osforensics_file=osforensics_file,
        include_autopsy=False,
        include_wireshark=False,
        include_osforensics=True,
    )


def launch_wireshark_workspace(base_url: str, wireshark_file: str | None = None) -> dict[str, Any]:
    return _launch_workspace(
        base_url=base_url,
        wireshark_file=wireshark_file,
        include_autopsy=False,
        include_wireshark=True,
    )


def launch_native_workspace(
    base_url: str,
    autopsy_import_file: str | None = None,
    wireshark_file: str | None = None,
    osforensics_file: str | None = None,
) -> dict[str, Any]:
    return _launch_workspace(
        base_url=base_url,
        autopsy_import_file=autopsy_import_file,
        wireshark_file=wireshark_file,
        osforensics_file=osforensics_file,
        include_autopsy=True,
        include_wireshark=True,
    )
