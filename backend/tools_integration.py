import json
import os
import shutil
import subprocess
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import runtime_env
from storage_paths import TOOL_CONFIG_PATH

if os.name == "nt":
    import ctypes
    from ctypes import wintypes

runtime_env.load_project_env()

BASE_DIR = Path(__file__).resolve().parent
DOWNLOAD_DIR = BASE_DIR / "downloads"

TOOL_ENV_VARS = {
    "autopsy": "AUTOPSY_PATH",
    "exiftool": "EXIFTOOL_PATH",
    "exiftool_gui": "EXIFTOOL_GUI_PATH",
    "strings": "STRINGS_PATH",
    "tshark": "TSHARK_PATH",
    "wireshark": "WIRESHARK_PATH",
    "hashdeep": "HASHDEEP_PATH",
    "ftk_imager": "FTK_IMAGER_PATH",
    "osforensics": "OSFORENSICS_PATH",
}

TOOL_CANDIDATES = {
    "autopsy": [
        os.environ.get("AUTOPSY_PATH", ""),
        r"C:\Program Files\Autopsy-4.22.1\bin\autopsy64.exe",
        r"C:\Program Files\Autopsy-4.22.1\bin\autopsy.exe",
        r"C:\Program Files\Autopsy\bin\autopsy64.exe",
        r"C:\Program Files\Autopsy\bin\autopsy.exe",
        "autopsy64.exe",
        "autopsy.exe",
        "autopsy",
    ],
    "exiftool": [
        os.environ.get("EXIFTOOL_PATH", ""),
        r"C:\Users\sapra\AppData\Local\Programs\ExifTool\ExifTool.exe",
        r"C:\ExifTool\exiftool.exe",
        "exiftool.exe",
        "exiftool",
    ],
    "exiftool_gui": [
        os.environ.get("EXIFTOOL_GUI_PATH", ""),
        r"C:\Users\sapra\AppData\Local\Programs\jExifToolGUI\jExifToolGUI.exe",
        r"C:\Program Files\jExifToolGUI\jExifToolGUI.exe",
        r"C:\Program Files (x86)\jExifToolGUI\jExifToolGUI.exe",
        "jExifToolGUI.exe",
    ],
    "strings": [
        os.environ.get("STRINGS_PATH", ""),
        r"C:\Tools\strings\strings64.exe",
        r"C:\Tools\strings\strings.exe",
        r"C:\Users\sapra\AppData\Local\Microsoft\WinGet\Packages\Microsoft.Sysinternals.Strings_Microsoft.Winget.Source_8wekyb3d8bbwe\strings64.exe",
        r"C:\Users\sapra\AppData\Local\Microsoft\WinGet\Packages\Microsoft.Sysinternals.Strings_Microsoft.Winget.Source_8wekyb3d8bbwe\strings.exe",
        r"C:\Sysinternals\strings.exe",
        "strings.exe",
        "strings",
    ],
    "tshark": [
        os.environ.get("TSHARK_PATH", ""),
        r"C:\Program Files\Wireshark\tshark.exe",
        "tshark.exe",
        "tshark",
    ],
    "wireshark": [
        os.environ.get("WIRESHARK_PATH", ""),
        r"C:\Program Files\Wireshark\Wireshark.exe",
        "Wireshark.exe",
        "wireshark.exe",
        "wireshark",
    ],
    "hashdeep": [
        os.environ.get("HASHDEEP_PATH", ""),
        r"C:\Tools\hashdeep\md5deep-4.4\hashdeep64.exe",
        r"C:\Tools\hashdeep\md5deep-4.4\hashdeep.exe",
        r"C:\Program Files\hashdeep\hashdeep64.exe",
        r"C:\Program Files\hashdeep\hashdeep.exe",
        "hashdeep64.exe",
        "hashdeep.exe",
        "hashdeep",
    ],
    "ftk_imager": [
        os.environ.get("FTK_IMAGER_PATH", ""),
        str(DOWNLOAD_DIR / "FTK Imager.exe"),
        r"C:\Program Files\Exterro\FTK Imager\FTK Imager.exe",
        r"C:\Program Files\Exterro\FTK Imager Lite\FTK Imager.exe",
        r"C:\Program Files\AccessData\FTK Imager\FTK Imager.exe",
        r"C:\Program Files\AccessData\FTK Imager Lite\FTK Imager.exe",
        r"C:\Program Files (x86)\Exterro\FTK Imager\FTK Imager.exe",
        r"C:\Program Files (x86)\Exterro\FTK Imager Lite\FTK Imager.exe",
        r"C:\Program Files (x86)\AccessData\FTK Imager\FTK Imager.exe",
        r"C:\Program Files (x86)\AccessData\FTK Imager Lite\FTK Imager.exe",
        "FTK Imager.exe",
        "ftkimager.exe",
        "FTK Imager",
    ],
    "osforensics": [
        os.environ.get("OSFORENSICS_PATH", ""),
        str(DOWNLOAD_DIR / "OSForensics.exe"),
        r"C:\Users\sapra\AppData\Local\Programs\OSForensics\OSForensics.exe",
        r"C:\Program Files\OSForensics\OSForensics.exe",
        r"C:\Program Files (x86)\OSForensics\OSForensics.exe",
        "OSForensics.exe",
        "OSForensics",
    ],
}

TOOL_LABELS = {
    "autopsy": "Autopsy",
    "exiftool": "ExifTool",
    "exiftool_gui": "ExifTool GUI",
    "strings": "Strings",
    "tshark": "Wireshark / TShark",
    "wireshark": "Wireshark",
    "hashdeep": "Hashdeep",
    "ftk_imager": "FTK Imager",
    "osforensics": "OSForensics",
}


def get_tool_display_name(tool_name: str, resolved_path: str | None = None) -> str:
    if tool_name == "ftk_imager":
        normalized_path = str(resolved_path or "").lower()
        if "lite" in normalized_path:
            return "FTK Imager Lite"
        if resolved_path:
            return "FTK Imager"
        return "FTK Imager / Lite"
    return TOOL_LABELS.get(tool_name, tool_name)

AUTOPSY_FORMAT_FAMILIES = {
    "disk_images": {
        "extensions": {".001", ".ad1", ".aff4", ".dd", ".dmg", ".e01", ".img", ".iso", ".raw", ".vhd", ".vhdx", ".vmdk"},
        "artifacts": [
            "partition layout review",
            "filesystem artifact triage",
            "deleted-file recovery workflow",
            "keyword hit review",
        ],
    },
    "memory_and_binary": {
        "extensions": {".bin", ".dmp", ".elf", ".exe", ".dll", ".mem"},
        "artifacts": [
            "printable string extraction",
            "binary header inspection",
            "embedded path review",
            "suspicious indicator triage",
        ],
    },
    "network": {
        "extensions": {".cap", ".pcap", ".pcapng"},
        "artifacts": [
            "protocol summary",
            "conversation timeline hints",
            "network IOC review",
        ],
    },
    "logs_and_records": {
        "extensions": {".csv", ".evtx", ".json", ".log", ".txt", ".xml"},
        "artifacts": [
            "timestamp review",
            "keyword search hits",
            "event clustering",
        ],
    },
    "archives_and_documents": {
        "extensions": {".7z", ".docx", ".eml", ".gz", ".pdf", ".pptx", ".rar", ".tar", ".xlsx", ".zip"},
        "artifacts": [
            "embedded metadata extraction",
            "container/file manifest review",
            "authoring timeline hints",
        ],
    },
    "media": {
        "extensions": {".gif", ".jpeg", ".jpg", ".mp4", ".png", ".tif", ".tiff", ".wav"},
        "artifacts": [
            "EXIF metadata review",
            "device/source hints",
            "creation and modification timeline",
        ],
    },
}
NETWORK_CAPTURE_EXTENSIONS = {".cap", ".pcap", ".pcapng"}
SUSPICIOUS_KEYWORDS = {
    "malware",
    "ransomware",
    "trojan",
    "credential",
    "powershell",
    "cmd.exe",
    "encrypt",
    "beacon",
    "suspicious",
}

if os.name == "nt":
    SEE_MASK_NOCLOSEPROCESS = 0x00000040
    SW_SHOWNORMAL = 1
    ERROR_CANCELLED = 1223
    SHELL32 = ctypes.WinDLL("shell32", use_last_error=True)
    KERNEL32 = ctypes.WinDLL("kernel32", use_last_error=True)

    class SHELLEXECUTEINFOW(ctypes.Structure):
        _fields_ = [
            ("cbSize", wintypes.DWORD),
            ("fMask", wintypes.ULONG),
            ("hwnd", wintypes.HWND),
            ("lpVerb", wintypes.LPCWSTR),
            ("lpFile", wintypes.LPCWSTR),
            ("lpParameters", wintypes.LPCWSTR),
            ("lpDirectory", wintypes.LPCWSTR),
            ("nShow", ctypes.c_int),
            ("hInstApp", wintypes.HINSTANCE),
            ("lpIDList", wintypes.LPVOID),
            ("lpClass", wintypes.LPCWSTR),
            ("hkeyClass", wintypes.HKEY),
            ("dwHotKey", wintypes.DWORD),
            ("hIcon", wintypes.HANDLE),
            ("hProcess", wintypes.HANDLE),
        ]

    SHELL32.ShellExecuteExW.argtypes = [ctypes.POINTER(SHELLEXECUTEINFOW)]
    SHELL32.ShellExecuteExW.restype = wintypes.BOOL
    KERNEL32.GetProcessId.argtypes = [wintypes.HANDLE]
    KERNEL32.GetProcessId.restype = wintypes.DWORD
    KERNEL32.CloseHandle.argtypes = [wintypes.HANDLE]
    KERNEL32.CloseHandle.restype = wintypes.BOOL


@dataclass(slots=True)
class GuiLaunchResult:
    success: bool
    pid: int | None = None
    elevated: bool = False
    error: str | None = None


def _utc_timestamp() -> str:
    return datetime.now(timezone.utc).isoformat()


def _build_scan_entry(step: str, status: str = "info", detail: str | None = None) -> dict[str, str]:
    entry = {
        "timestamp": _utc_timestamp(),
        "step": step,
        "status": status,
    }
    if detail:
        entry["detail"] = detail
    return entry


def _success(tool: str, data: Any) -> dict[str, Any]:
    return {
        "status": "success",
        "tool": tool,
        "data": data,
    }


def _error(message: str) -> dict[str, str]:
    return {
        "status": "error",
        "message": message,
    }


def _load_tool_path_overrides() -> dict[str, str]:
    if not TOOL_CONFIG_PATH.exists():
        return {}

    try:
        payload = json.loads(TOOL_CONFIG_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}

    tools = payload.get("tools", payload) if isinstance(payload, dict) else {}
    overrides: dict[str, str] = {}
    for tool_name, value in tools.items():
        if isinstance(value, dict):
            candidate = value.get("path")
        elif isinstance(value, str):
            candidate = value
        else:
            candidate = None
        if candidate:
            overrides[tool_name] = candidate
    return overrides


def get_tool_candidates(
    tool_name: str,
    configured_paths: dict[str, str] | None = None,
) -> list[str]:
    configured_paths = configured_paths if configured_paths is not None else _load_tool_path_overrides()
    candidates: list[str] = []

    configured_path = configured_paths.get(tool_name)
    if configured_path:
        candidates.append(configured_path)

    for candidate in TOOL_CANDIDATES.get(tool_name, []):
        if not candidate or candidate in candidates:
            continue
        candidates.append(candidate)

    return candidates


def _resolve_tool_path(
    tool_name: str,
    configured_paths: dict[str, str] | None = None,
) -> str | None:
    for candidate in get_tool_candidates(tool_name, configured_paths=configured_paths):
        if not candidate:
            continue
        candidate_path = Path(candidate)
        if candidate_path.exists():
            return str(candidate_path)
        resolved = shutil.which(candidate)
        if resolved:
            return resolved
    return None


def _normalize_windows_path(value: str | os.PathLike[str] | None) -> str | None:
    if value is None:
        return None
    normalized = os.path.normcase(os.path.normpath(str(value).strip()))
    return normalized or None


def _merge_path_entries(
    preferred_entries: list[str],
    existing_path: str,
    blocked_entries: set[str] | None = None,
) -> str:
    blocked_entries = blocked_entries or set()
    merged_entries: list[str] = []
    seen_entries: set[str] = set()

    for entry in [*preferred_entries, *existing_path.split(os.pathsep)]:
        cleaned_entry = entry.strip()
        normalized_entry = _normalize_windows_path(cleaned_entry)
        if not cleaned_entry or not normalized_entry:
            continue
        if normalized_entry in blocked_entries or normalized_entry in seen_entries:
            continue
        merged_entries.append(cleaned_entry)
        seen_entries.add(normalized_entry)

    return os.pathsep.join(merged_entries)


def get_tool_statuses() -> dict[str, dict[str, Any]]:
    configured_paths = _load_tool_path_overrides()
    statuses: dict[str, dict[str, Any]] = {}
    for tool_name in TOOL_CANDIDATES:
        resolved_path = _resolve_tool_path(tool_name, configured_paths=configured_paths)
        display_name = get_tool_display_name(tool_name, resolved_path)
        if resolved_path:
            hint = f"{display_name} detected"
        elif tool_name == "ftk_imager":
            hint = (
                "Install FTK Imager or FTK Imager Lite and set FTK_IMAGER_PATH, or place "
                "FTK Imager.exe in backend/downloads."
            )
        else:
            hint = f"Set {tool_name.upper()}_PATH or install {TOOL_LABELS.get(tool_name, tool_name)}"
        statuses[tool_name] = {
            "name": display_name,
            "available": bool(resolved_path),
            "path": resolved_path,
            "status": "ready" if resolved_path else "not_installed",
            "hint": hint,
            "env_var": TOOL_ENV_VARS.get(tool_name),
            "candidates": get_tool_candidates(tool_name, configured_paths=configured_paths),
        }
    return statuses


def export_tool_inventory() -> dict[str, Any]:
    inventory = {
        "generated_at": _utc_timestamp(),
        "config_path": str(TOOL_CONFIG_PATH),
        "tools": get_tool_statuses(),
    }
    TOOL_CONFIG_PATH.write_text(json.dumps(inventory, indent=2), encoding="utf-8")
    return inventory


def _run_command(command: list[str], timeout: int = 60) -> tuple[bool, str]:
    try:
        completed = subprocess.run(
            command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            check=False,
        )
    except FileNotFoundError:
        return False, "Tool executable not found"
    except subprocess.TimeoutExpired:
        return False, "Command timed out"
    except Exception as exc:
        return False, str(exc)

    output = (completed.stdout or completed.stderr or "").strip()
    if completed.returncode == 0:
        return True, output
    return False, output or f"Command failed with code {completed.returncode}"


def _launch_via_shell_execute(command: list[str], working_directory: str | None = None) -> GuiLaunchResult:
    if os.name != "nt":
        return GuiLaunchResult(
            success=False,
            error="Tool requires Windows elevation, but elevation fallback is unavailable on this platform.",
        )

    execute_info = SHELLEXECUTEINFOW()
    execute_info.cbSize = ctypes.sizeof(SHELLEXECUTEINFOW)
    execute_info.fMask = SEE_MASK_NOCLOSEPROCESS
    execute_info.lpVerb = "runas"
    execute_info.lpFile = command[0]
    execute_info.lpParameters = subprocess.list2cmdline(command[1:]) if len(command) > 1 else None

    executable_path = Path(command[0])
    if working_directory:
        execute_info.lpDirectory = working_directory
    elif executable_path.exists():
        execute_info.lpDirectory = str(executable_path.resolve().parent)
    execute_info.nShow = SW_SHOWNORMAL

    if not SHELL32.ShellExecuteExW(ctypes.byref(execute_info)):
        error_code = ctypes.get_last_error() or 740
        if error_code == ERROR_CANCELLED:
            return GuiLaunchResult(success=False, error="Windows elevation prompt was cancelled.")
        return GuiLaunchResult(success=False, error=str(ctypes.WinError(error_code)))

    process_id = None
    if execute_info.hProcess:
        process_id = int(KERNEL32.GetProcessId(execute_info.hProcess) or 0) or None
        KERNEL32.CloseHandle(execute_info.hProcess)

    return GuiLaunchResult(success=True, pid=process_id, elevated=True)


def spawn_gui_process(
    command: list[str],
    extra_env: dict[str, str] | None = None,
    cwd: str | None = None,
) -> GuiLaunchResult:
    try:
        env = os.environ.copy()
        if extra_env:
            env.update(extra_env)
        process = subprocess.Popen(
            command,
            cwd=cwd,
            env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        return GuiLaunchResult(success=True, pid=process.pid)
    except FileNotFoundError:
        return GuiLaunchResult(success=False, error="Tool executable not found")
    except OSError as exc:
        if os.name == "nt" and getattr(exc, "winerror", None) == 740:
            return _launch_via_shell_execute(command, working_directory=cwd)
        return GuiLaunchResult(success=False, error=str(exc))
    except Exception as exc:
        return GuiLaunchResult(success=False, error=str(exc))


def _spawn_gui_process(command: list[str]) -> tuple[bool, str]:
    result = spawn_gui_process(command)
    if result.success:
        return True, str(result.pid or 0)
    return False, result.error or "GUI launch failed"


def _normalize_extension(file_path: str) -> str:
    return Path(file_path).suffix.lower()


def _detect_autopsy_family(file_path: str) -> tuple[str, list[str]]:
    extension = _normalize_extension(file_path)
    for family_name, family in AUTOPSY_FORMAT_FAMILIES.items():
        if extension in family["extensions"]:
            return family_name, list(family["artifacts"])
    return (
        "generic",
        [
            "metadata inspection",
            "hash verification",
            "string extraction",
        ],
    )


def _summarize_metadata_fields(metadata: Any) -> dict[str, Any]:
    if not isinstance(metadata, dict):
        return {"raw": metadata}

    interesting_keys = [
        "FileName",
        "FileType",
        "MIMEType",
        "FileSize",
        "CreateDate",
        "ModifyDate",
        "Author",
        "Creator",
        "CompanyName",
        "ProductName",
        "ImageWidth",
        "ImageHeight",
    ]
    summary = {key: metadata[key] for key in interesting_keys if key in metadata}
    return summary or metadata


def _summarize_strings_output(strings_result: dict[str, Any]) -> dict[str, Any]:
    data = strings_result.get("data", {}) if isinstance(strings_result, dict) else {}
    lines = data.get("strings", []) if isinstance(data, dict) else []
    suspicious_hits = [
        line for line in lines if any(keyword in line.lower() for keyword in SUSPICIOUS_KEYWORDS)
    ]
    return {
        "count": data.get("count", len(lines)) if isinstance(data, dict) else len(lines),
        "sample": lines[:20],
        "suspicious_hits": suspicious_hits[:20],
    }


def extract_metadata(file_path: str) -> dict[str, Any]:
    executable = _resolve_tool_path("exiftool")
    if not executable:
        return _error("ExifTool executable not found")

    success, output = _run_command([executable, "-j", file_path])
    if not success:
        return _error(output)

    try:
        parsed = json.loads(output) if output else []
    except json.JSONDecodeError:
        parsed = output

    if isinstance(parsed, list) and len(parsed) == 1:
        parsed = parsed[0]

    return _success("exiftool", parsed)


def extract_strings(file_path: str) -> dict[str, Any]:
    executable = _resolve_tool_path("strings")
    if not executable:
        return _error("Strings executable not found")

    commands = [
        [executable, "-accepteula", "-nobanner", file_path],
        [executable, "-accepteula", file_path],
        [executable, file_path],
    ]
    last_error = "Strings extraction failed"
    for command in commands:
        success, output = _run_command(command)
        if success:
            lines = [line.strip() for line in output.splitlines() if line.strip()]
            return _success(
                "strings",
                {
                    "count": len(lines),
                    "strings": lines[:200],
                },
            )
        last_error = output

    return _error(last_error)


def analyze_pcap(file_path: str) -> dict[str, Any]:
    executable = _resolve_tool_path("tshark")
    if not executable:
        return _error("TShark executable not found")

    scan_log = [
        _build_scan_entry("Capture evidence received for Wireshark/TShark scan"),
        _build_scan_entry("Running TShark protocol hierarchy summary"),
    ]
    success, output = _run_command([executable, "-r", file_path, "-q", "-z", "io,phs"])
    if not success:
        scan_log.append(_build_scan_entry("TShark scan failed", "error", output))
        return _error(output)

    preview_lines = [line for line in output.splitlines()[:24] if line.strip()]
    scan_log.append(_build_scan_entry("Protocol hierarchy summary created", "completed"))

    return _success(
        "tshark",
        {
            "summary": output,
            "preview_lines": preview_lines,
            "scan_log": scan_log,
        },
    )


def _scan_desktop_evidence(
    file_path: str,
    tool_key: str,
    tool_label: str,
    scan_type: str,
) -> dict[str, Any]:
    evidence_path = Path(file_path)
    family_name, artifact_candidates = _detect_autopsy_family(file_path)
    scan_log = [
        _build_scan_entry(f"{tool_label} evidence triage started"),
        _build_scan_entry("Evidence family classified", "completed", family_name),
        _build_scan_entry("Running metadata extraction"),
    ]
    metadata_result = extract_metadata(file_path)
    scan_log.append(
        _build_scan_entry(
            "Metadata extraction completed" if metadata_result.get("status") == "success" else "Metadata extraction failed",
            "completed" if metadata_result.get("status") == "success" else "error",
        )
    )
    scan_log.append(_build_scan_entry("Running printable-string extraction"))
    strings_result = extract_strings(file_path)
    scan_log.append(
        _build_scan_entry(
            "String extraction completed" if strings_result.get("status") == "success" else "String extraction failed",
            "completed" if strings_result.get("status") == "success" else "error",
        )
    )
    scan_log.append(_build_scan_entry("Generating integrity hashes"))
    hash_result = generate_hash(file_path)
    scan_log.append(
        _build_scan_entry(
            "Hash generation completed" if hash_result.get("status") == "success" else "Hash generation failed",
            "completed" if hash_result.get("status") == "success" else "error",
        )
    )
    network_result = (
        analyze_pcap(file_path)
        if _normalize_extension(file_path) in NETWORK_CAPTURE_EXTENSIONS
        else None
    )
    if isinstance(network_result, dict):
        scan_log.append(
            _build_scan_entry(
                "Network capture review completed" if network_result.get("status") == "success" else "Network capture review failed",
                "completed" if network_result.get("status") == "success" else "error",
            )
        )

    suspicious_indicators: list[str] = []
    strings_summary = _summarize_strings_output(strings_result) if strings_result.get("status") == "success" else {}
    if strings_summary.get("suspicious_hits"):
        suspicious_indicators.append(
            f"{len(strings_summary['suspicious_hits'])} suspicious printable string(s) found"
        )
    if metadata_result.get("status") != "success":
        suspicious_indicators.append("Metadata extraction unavailable")
    if hash_result.get("status") != "success":
        suspicious_indicators.append("Hash generation unavailable")

    if isinstance(network_result, dict) and network_result.get("status") == "success":
        artifact_candidates.append("packet protocol hierarchy review")

    return _success(
        f"{tool_key}_scan",
        {
            "scan_type": scan_type,
            "file_name": evidence_path.name,
            "extension": evidence_path.suffix.lower() or "unknown",
            "size": evidence_path.stat().st_size if evidence_path.exists() else None,
            "family": family_name,
            "supported_formats": {
                family: sorted(family_profile["extensions"])
                for family, family_profile in AUTOPSY_FORMAT_FAMILIES.items()
            },
            "artifact_candidates": artifact_candidates,
            "metadata_summary": _summarize_metadata_fields(metadata_result.get("data")),
            "strings_summary": strings_summary,
            "hash_summary": hash_result.get("data"),
            "network_summary": network_result.get("data") if isinstance(network_result, dict) else None,
            "suspicious_indicators": suspicious_indicators,
            "scan_log": scan_log,
            "tool_chain": {
                "metadata": metadata_result.get("status"),
                "strings": strings_result.get("status"),
                "hash": hash_result.get("status"),
                "network": network_result.get("status") if isinstance(network_result, dict) else "not_applicable",
            },
        },
    )


def scan_autopsy_evidence(file_path: str) -> dict[str, Any]:
    return _scan_desktop_evidence(
        file_path=file_path,
        tool_key="autopsy",
        tool_label="Autopsy-style",
        scan_type="autopsy_style_triage",
    )


def scan_osforensics_evidence(file_path: str) -> dict[str, Any]:
    return _scan_desktop_evidence(
        file_path=file_path,
        tool_key="osforensics",
        tool_label="OSForensics",
        scan_type="osforensics_triage",
    )


def scan_ftk_imager_evidence(file_path: str) -> dict[str, Any]:
    result = _scan_desktop_evidence(
        file_path=file_path,
        tool_key="ftk_imager",
        tool_label="FTK Imager",
        scan_type="ftk_imager_prep",
    )
    data = result.get("data")
    if isinstance(data, dict):
        data["acquisition_hints"] = [
            "Confirm the source media is write-blocked before imaging.",
            "Record the evidence identifier and destination path before acquisition.",
            "Verify hashes after export or image creation completes.",
        ]
    return result


def launch_autopsy(file_path: str | None = None) -> dict[str, Any]:
    executable = _resolve_tool_path("autopsy")
    if not executable:
        return _error("Autopsy executable not found")

    launch_result = spawn_gui_process([executable])
    if not launch_result.success:
        return _error(launch_result.error or "Autopsy launch failed")

    return _success(
        "autopsy",
        {
            "pid": launch_result.pid,
            "elevation_requested": launch_result.elevated,
            "import_file": file_path,
            "message": (
                (
                    "Autopsy launch requested. Import the exported evidence file from the Autopsy UI."
                    if file_path
                    else "Autopsy launch requested. Approve the Windows elevation prompt if it appears."
                )
                if launch_result.elevated
                else (
                    "Autopsy launched. Import the exported evidence file from the Autopsy UI."
                    if file_path
                    else "Autopsy launched successfully."
                )
            ),
        },
    )


def launch_wireshark(file_path: str | None = None) -> dict[str, Any]:
    executable = _resolve_tool_path("wireshark")
    if not executable:
        return _error("Wireshark executable not found")

    command = [executable]
    if file_path:
        command.append(file_path)

    launch_result = spawn_gui_process(command)
    if not launch_result.success:
        return _error(launch_result.error or "Wireshark launch failed")

    return _success(
        "wireshark",
        {
            "pid": launch_result.pid,
            "elevation_requested": launch_result.elevated,
            "opened_file": file_path,
            "message": (
                "Wireshark launch requested. Approve the Windows elevation prompt if it appears."
                if launch_result.elevated
                else "Wireshark launched successfully."
            ),
        },
    )


def launch_osforensics(file_path: str | None = None) -> dict[str, Any]:
    executable = _resolve_tool_path("osforensics")
    if not executable:
        return _error("OSForensics executable not found")

    launch_result = spawn_gui_process([executable])
    if not launch_result.success:
        return _error(launch_result.error or "OSForensics launch failed")

    return _success(
        "osforensics",
        {
            "pid": launch_result.pid,
            "elevation_requested": launch_result.elevated,
            "import_file": file_path,
            "message": (
                (
                    "OSForensics launch requested. Approve the Windows elevation prompt, then import the exported evidence file from the OSForensics UI."
                    if file_path
                    else "OSForensics launch requested. Approve the Windows elevation prompt if it appears."
                )
                if launch_result.elevated
                else (
                    "OSForensics launched. Import the exported evidence file from the OSForensics UI."
                    if file_path
                    else "OSForensics launched successfully."
                )
            ),
        },
    )


def launch_ftk_imager(file_path: str | None = None) -> dict[str, Any]:
    executable = _resolve_tool_path("ftk_imager")
    if not executable:
        return _error("FTK Imager executable not found")

    command = [executable]
    if file_path:
        command.append(file_path)

    launch_result = spawn_gui_process(command)
    if not launch_result.success:
        return _error(launch_result.error or "FTK Imager launch failed")

    return _success(
        "ftk_imager",
        {
            "pid": launch_result.pid,
            "elevation_requested": launch_result.elevated,
            "opened_file": file_path,
            "message": (
                "FTK Imager launch requested with the selected evidence file. Approve the Windows elevation prompt if it appears."
                if launch_result.elevated
                else (
                    "FTK Imager launched with the selected evidence file."
                    if file_path
                    else "FTK Imager launched successfully."
                )
            ),
        },
    )


def launch_exiftool_gui(file_path: str | None = None) -> dict[str, Any]:
    gui_executable = _resolve_tool_path("exiftool_gui")
    if not gui_executable:
        return _error("ExifTool GUI executable not found")

    gui_directory = Path(gui_executable).resolve().parent
    exiftool_executable = _resolve_tool_path("exiftool")
    exiftool_directory = Path(exiftool_executable).resolve().parent if exiftool_executable else None

    # jExifToolGUI falls back to PATH when its saved preference is stale. If multiple
    # ExifTool.exe copies are present on PATH, it can concatenate the matches into one
    # invalid command path. Expose exactly one canonical ExifTool location.
    bundled_exiftool = gui_directory / "ExifTool.exe"
    preferred_exiftool_executable = (
        bundled_exiftool
        if bundled_exiftool.exists()
        else (Path(exiftool_executable).resolve() if exiftool_executable else None)
    )
    preferred_exiftool_directory = preferred_exiftool_executable.parent if preferred_exiftool_executable else gui_directory

    blocked_path_entries: set[str] = set()
    for directory in [gui_directory, exiftool_directory]:
        normalized_directory = _normalize_windows_path(directory)
        preferred_directory = _normalize_windows_path(preferred_exiftool_directory)
        if normalized_directory and normalized_directory != preferred_directory:
            blocked_path_entries.add(normalized_directory)

    merged_path = _merge_path_entries(
        [str(preferred_exiftool_directory)],
        os.environ.get("PATH", ""),
        blocked_entries=blocked_path_entries,
    )

    startup_directory = str(gui_directory)
    if file_path:
        candidate = Path(file_path)
        if candidate.exists():
            startup_directory = str(candidate.resolve().parent)

    launch_result = spawn_gui_process(
        [gui_executable],
        extra_env={
            "PATH": merged_path,
            "EXIFTOOL_PATH": str(preferred_exiftool_executable) if preferred_exiftool_executable else "",
        },
        cwd=startup_directory,
    )
    if not launch_result.success:
        return _error(launch_result.error or "ExifTool GUI launch failed")

    return _success(
        "exiftool_gui",
        {
            "pid": launch_result.pid,
            "elevation_requested": launch_result.elevated,
            "opened_file": file_path,
            "startup_directory": startup_directory,
            "exiftool_path": str(preferred_exiftool_executable) if preferred_exiftool_executable else None,
            "message": (
                "ExifTool GUI launch requested. Approve the Windows elevation prompt if it appears."
                if launch_result.elevated
                else (
                    "ExifTool GUI launched. Browse to the prepared evidence file from the selected folder."
                    if file_path
                    else "ExifTool GUI launched successfully."
                )
            ),
        },
    )


def generate_hash(file_path: str) -> dict[str, Any]:
    executable = _resolve_tool_path("hashdeep")
    if not executable:
        return _error("Hashdeep executable not found")

    success, output = _run_command([executable, "-c", "md5,sha256", file_path])
    if not success:
        return _error(output)

    parsed_record: dict[str, str] | None = None
    header: list[str] | None = None
    for line in output.splitlines():
        cleaned = line.strip()
        if not cleaned:
            continue
        if cleaned.startswith("%%%%"):
            cleaned = cleaned.replace("%%%%", "", 1).strip()
            if "," in cleaned and cleaned.lower().startswith("size,"):
                header = [part.strip() for part in cleaned.split(",")]
            continue
        if header and "," in cleaned:
            values = [part.strip() for part in cleaned.split(",")]
            if len(values) >= len(header):
                parsed_record = dict(zip(header, values[: len(header)]))
                break

    return _success(
        "hashdeep",
        parsed_record or {"raw_output": output},
    )
