import hashlib
import base64
import json
import mimetypes
import hmac
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable

import runtime_env
import database
import gui_workspace
import output_email
import storage_paths
import tools_integration
from tools import disk_analysis, log_analysis, memory_analysis, network_analysis

runtime_env.load_project_env()

try:
    from pydantic import BaseModel, Field
except ImportError:
    BaseModel = None
    Field = None

try:
    from fastapi import FastAPI, File, Form, HTTPException, Request, UploadFile
    from fastapi.middleware.cors import CORSMiddleware
    from fastapi.responses import JSONResponse, RedirectResponse, Response
    FASTAPI_AVAILABLE = True
except ImportError:
    FastAPI = None
    File = None
    Form = None
    HTTPException = None
    Request = None
    UploadFile = None
    CORSMiddleware = None
    JSONResponse = None
    RedirectResponse = None
    Response = None
    FASTAPI_AVAILABLE = False

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent
FRONTEND_DIR = PROJECT_DIR / "frontend"
UPLOAD_DIR = Path(tempfile.gettempdir()) / "digital-forensics-platform-runtime"
ACCOUNT_DATA_DIR = storage_paths.ACCOUNT_DATA_DIR

DEFAULT_TOOL_PATHS = {
    "autopsy": tools_integration.TOOL_CANDIDATES["autopsy"],
    "exiftool": tools_integration.TOOL_CANDIDATES["exiftool"],
    "exiftool_gui": tools_integration.TOOL_CANDIDATES["exiftool_gui"],
    "strings": tools_integration.TOOL_CANDIDATES["strings"],
    "tshark": tools_integration.TOOL_CANDIDATES["tshark"],
    "wireshark": tools_integration.TOOL_CANDIDATES["wireshark"],
    "hashdeep": tools_integration.TOOL_CANDIDATES["hashdeep"],
    "ftk_imager": tools_integration.TOOL_CANDIDATES["ftk_imager"],
    "osforensics": tools_integration.TOOL_CANDIDATES["osforensics"],
}

TOOL_ROUTE_DEFINITIONS = {
    "disk": {
        "display_name": "Disk / Hashdeep",
        "label": "Disk Analysis",
        "description": "Verify disk images and other file-system artifacts with Hashdeep-backed integrity fingerprints.",
        "external_tool": "hashdeep",
        "handler": disk_analysis.analyze,
    },
    "memory": {
        "display_name": "Memory / Strings",
        "label": "Memory Analysis",
        "description": "Inspect memory dumps and identify volatile indicators with Strings extraction.",
        "external_tool": "strings",
        "handler": memory_analysis.analyze,
    },
    "network": {
        "display_name": "Network / Wireshark",
        "label": "Network Analysis",
        "description": "Inspect packet captures and identify protocol activity through Wireshark TShark.",
        "external_tool": "tshark",
        "handler": network_analysis.analyze,
    },
    "log": {
        "display_name": "Log / Internal",
        "label": "Log Analysis",
        "description": "Inspect log files for suspicious keywords and event density.",
        "external_tool": None,
        "handler": log_analysis.analyze,
    },
    "general": {
        "display_name": "General / ExifTool",
        "label": "General Analysis",
        "description": "Gather file metadata through ExifTool and enrich generic file context without a packet or disk-specific workflow.",
        "external_tool": "exiftool",
        "handler": None,
    },
}

HIDDEN_TOOL_CARD_KEYS = {"disk"}

GUI_TOOL_DEFINITIONS = {
    "autopsy": {
        "display_name": "Autopsy",
        "label": "Autopsy",
        "description": "Launch the Autopsy forensic workstation for case-based evidence review.",
        "external_tool": "autopsy",
        "launcher": tools_integration.launch_autopsy,
        "supports_empty_launch": True,
    },
    "osforensics": {
        "display_name": "OSForensics",
        "label": "OSForensics",
        "description": "Launch the OSForensics desktop workstation for Windows-centric evidence review.",
        "external_tool": "osforensics",
        "launcher": tools_integration.launch_osforensics,
        "supports_empty_launch": True,
    },
    "ftk_imager": {
        "display_name": "FTK Imager / Lite",
        "label": "FTK Imager / Lite",
        "description": "Launch FTK Imager or FTK Imager Lite for disk, memory, and logical image review after evidence prep.",
        "external_tool": "ftk_imager",
        "launcher": tools_integration.launch_ftk_imager,
        "supports_empty_launch": True,
    },
    "exiftool": {
        "display_name": "ExifTool GUI",
        "label": "ExifTool GUI",
        "description": "Launch the ExifTool desktop metadata interface for interactive metadata review.",
        "external_tool": "exiftool_gui",
        "launcher": tools_integration.launch_exiftool_gui,
        "supports_empty_launch": True,
    },
    "wireshark": {
        "display_name": "Wireshark",
        "label": "Wireshark",
        "description": "Launch the Wireshark desktop interface with an exported capture or evidence file.",
        "external_tool": "wireshark",
        "launcher": tools_integration.launch_wireshark,
        "supports_empty_launch": True,
    },
}

WORKBENCH_PROFILES = {
    "autopsy": {
        "label": "Autopsy Workbench",
        "description": "Run Autopsy-style evidence triage for disk images, archives, logs, and case artifacts, then launch the Autopsy GUI for deeper review.",
        "engine": "Autopsy-style triage",
        "accepted_formats": [
            ".001", ".aff4", ".bin", ".csv", ".dd", ".dmp", ".docx", ".e01",
            ".evtx", ".img", ".json", ".log", ".pcap", ".pcapng", ".pdf",
            ".raw", ".txt", ".vhd", ".vhdx", ".vmdk", ".zip",
        ],
        "accept_attribute": ".001,.aff4,.bin,.csv,.dd,.dmp,.docx,.e01,.evtx,.img,.json,.log,.pcap,.pcapng,.pdf,.raw,.txt,.vhd,.vhdx,.vmdk,.zip",
        "page_route": "/workbench/autopsy",
        "primary_route": "/api/workbench/autopsy",
        "primary_action": "Run Autopsy Triage",
        "secondary_route": "/api/tools/autopsy/open",
        "secondary_action": "Open In Autopsy",
        "workspace_route": "/api/workspace/autopsy-launch",
        "workspace_action": "Launch Autopsy Workspace",
        "supports_existing_evidence": True,
        "mode": "scan_and_gui",
        "source_placeholder": "Paste an HTTP/HTTPS evidence URL or a project file path such as backend/sample.pcap",
        "activity_label": "triage",
        "log_section_tag": "Live Triage Log",
        "log_section_title": "Artifact review timeline and Autopsy-related events",
        "history_section_tag": "Recent Triage Logs",
        "history_section_title": "Latest Autopsy-related backend activity",
        "empty_log_text": "Live triage events will appear here.",
        "empty_history_text": "Run Autopsy triage once and recent backend activity will appear here.",
        "ready_message": "Choose evidence to start Autopsy triage.",
        "initial_log_step": "Workbench ready for triage",
    },
    "wireshark": {
        "label": "Wireshark Workbench",
        "description": "Analyze packet captures with TShark summaries and open the same evidence inside the Wireshark desktop UI.",
        "engine": "Wireshark / TShark",
        "accepted_formats": [".cap", ".pcap", ".pcapng"],
        "accept_attribute": ".cap,.pcap,.pcapng",
        "page_route": "/workbench/wireshark",
        "primary_route": "/api/workbench/wireshark",
        "primary_action": "Analyze Capture",
        "secondary_route": "/api/tools/wireshark/open",
        "secondary_action": "Open In Wireshark",
        "workspace_route": "/api/workspace/wireshark-launch",
        "workspace_action": "Launch Wireshark Workspace",
        "supports_existing_evidence": True,
        "mode": "scan_and_gui",
        "source_placeholder": "Paste a PCAP URL or a project path such as backend/sample.pcap",
        "activity_label": "capture analysis",
        "log_section_tag": "Packet Analysis Log",
        "log_section_title": "TShark and Wireshark capture activity",
        "history_section_tag": "Recent Capture Logs",
        "history_section_title": "Latest network-analysis activity for this lab",
        "empty_log_text": "Packet-analysis events will appear here.",
        "empty_history_text": "Run a capture analysis and recent network logs will appear here.",
        "ready_message": "Choose a PCAP source to begin capture analysis.",
        "initial_log_step": "Workbench ready for capture analysis",
    },
    "osforensics": {
        "label": "OSForensics Workbench",
        "description": "Run OSForensics-style evidence triage for Windows artifacts, executables, logs, archives, and captured evidence before launching the desktop workstation.",
        "engine": "OSForensics",
        "accepted_formats": [
            ".001", ".7z", ".bin", ".csv", ".dd", ".dll", ".dmp", ".evtx",
            ".exe", ".img", ".json", ".lnk", ".log", ".pcap", ".pcapng",
            ".pf", ".raw", ".reg", ".txt", ".vhd", ".vhdx", ".zip",
        ],
        "accept_attribute": ".001,.7z,.bin,.csv,.dd,.dll,.dmp,.evtx,.exe,.img,.json,.lnk,.log,.pcap,.pcapng,.pf,.raw,.reg,.txt,.vhd,.vhdx,.zip",
        "page_route": "/workbench/osforensics",
        "primary_route": "/api/workbench/osforensics",
        "primary_action": "Run OSForensics Triage",
        "secondary_route": "/api/tools/osforensics/open",
        "secondary_action": "Open In OSForensics",
        "workspace_route": "/api/workspace/osforensics-launch",
        "workspace_action": "Launch OSForensics Workspace",
        "supports_existing_evidence": True,
        "mode": "scan_and_gui",
        "source_placeholder": "Paste a Windows evidence URL or a project path such as backend/input.json",
        "activity_label": "windows triage",
        "log_section_tag": "Windows Triage Log",
        "log_section_title": "OSForensics preflight activity and related backend events",
        "history_section_tag": "Recent Windows Triage",
        "history_section_title": "Latest OSForensics-related backend activity",
        "empty_log_text": "Windows triage activity will appear here.",
        "empty_history_text": "Run OSForensics triage once and recent backend activity will appear here.",
        "ready_message": "Choose evidence to start OSForensics triage.",
        "initial_log_step": "Workbench ready for Windows evidence triage",
    },
    "ftk_imager": {
        "label": "FTK Imager Workbench",
        "description": "Open the installed FTK Imager desktop tool directly from the browser workbench without extra upload or output steps.",
        "engine": "FTK Imager / Lite",
        "accepted_formats": [
            ".001", ".ad1", ".aff4", ".bin", ".dd", ".dmg", ".dmp", ".e01",
            ".img", ".iso", ".mem", ".raw", ".txt", ".vhd", ".vhdx", ".zip",
        ],
        "accept_attribute": ".001,.ad1,.aff4,.bin,.dd,.dmg,.dmp,.e01,.img,.iso,.mem,.raw,.txt,.vhd,.vhdx,.zip",
        "page_route": "/workbench/ftk_imager",
        "primary_route": "/api/workbench/ftk_imager",
        "primary_action": "Run FTK Prep",
        "secondary_route": "/api/tools/ftk_imager/open",
        "secondary_action": "Launch FTK Imager",
        "workspace_route": None,
        "workspace_action": None,
        "supports_existing_evidence": True,
        "mode": "scan_and_gui",
        "launch_only": True,
        "auto_launch": False,
        "launch_panel_title": "Launch FTK Imager",
        "launch_panel_copy": "This page is connected directly to the installed Windows FTK Imager. Click the launch button when you want to open the desktop tool.",
        "source_placeholder": "Paste an image path or evidence URL such as backend/input.json",
        "activity_label": "imaging prep",
        "log_section_tag": "Imaging Prep Log",
        "log_section_title": "FTK Imager / Lite prep activity and related backend events",
        "history_section_tag": "Recent Imaging Prep",
        "history_section_title": "Latest FTK Imager / Lite backend activity",
        "empty_log_text": "Imaging-prep activity will appear here.",
        "empty_history_text": "Run FTK prep once and recent backend activity will appear here.",
        "ready_message": "Click Launch FTK Imager to open the installed desktop tool.",
        "initial_log_step": "Workbench ready for imaging prep",
    },
    "exiftool": {
        "label": "ExifTool Metadata Lab",
        "description": "Extract structured metadata from media, documents, archives, and executable files, then launch ExifTool GUI for interactive review when needed.",
        "engine": "ExifTool",
        "accepted_formats": [".docx", ".exe", ".jpg", ".jpeg", ".json", ".mov", ".mp4", ".pdf", ".png", ".pptx", ".tif", ".tiff", ".wav", ".xlsx", ".zip"],
        "accept_attribute": ".docx,.exe,.jpg,.jpeg,.json,.mov,.mp4,.pdf,.png,.pptx,.tif,.tiff,.wav,.xlsx,.zip",
        "page_route": "/workbench/exiftool",
        "primary_route": "/api/workbench/exiftool",
        "primary_action": "Extract Metadata",
        "secondary_route": "/api/tools/exiftool/open",
        "secondary_action": "Open In ExifTool GUI",
        "workspace_route": None,
        "workspace_action": None,
        "supports_existing_evidence": True,
        "mode": "scan_and_gui",
        "source_placeholder": "Paste an evidence URL or project path for metadata extraction",
        "activity_label": "metadata extraction",
        "log_section_tag": "Metadata Activity",
        "log_section_title": "Metadata extraction steps and backend activity",
        "history_section_tag": "Recent Metadata Activity",
        "history_section_title": "Latest ExifTool-related backend activity",
        "empty_log_text": "Metadata extraction activity will appear here.",
        "empty_history_text": "Run metadata extraction once and recent activity will appear here.",
        "ready_message": "Choose evidence to extract metadata.",
        "initial_log_step": "Workbench ready for metadata extraction",
    },
    "strings": {
        "label": "Strings Memory Lab",
        "description": "Run printable-string extraction against dumps, binaries, raw images, and suspicious payloads from a dedicated triage surface.",
        "engine": "Strings",
        "accepted_formats": [".bin", ".dll", ".dmp", ".elf", ".exe", ".img", ".log", ".mem", ".raw", ".txt"],
        "accept_attribute": ".bin,.dll,.dmp,.elf,.exe,.img,.log,.mem,.raw,.txt",
        "page_route": "/workbench/strings",
        "primary_route": "/api/workbench/strings",
        "primary_action": "Extract Strings",
        "secondary_route": None,
        "secondary_action": None,
        "workspace_route": None,
        "workspace_action": None,
        "supports_existing_evidence": True,
        "mode": "scan_only",
        "source_placeholder": "Paste a dump or binary URL/path for strings extraction",
        "activity_label": "string extraction",
        "log_section_tag": "Extraction Activity",
        "log_section_title": "String extraction steps and backend activity",
        "history_section_tag": "Recent Extraction Activity",
        "history_section_title": "Latest Strings-related backend activity",
        "empty_log_text": "String extraction activity will appear here.",
        "empty_history_text": "Run string extraction once and recent activity will appear here.",
        "ready_message": "Choose evidence to extract printable strings.",
        "initial_log_step": "Workbench ready for string extraction",
        "show_stored_evidence": False,
        "hide_summary_section": True,
        "inline_output_actions": True,
        "show_secondary_output": False,
        "show_log_section": False,
        "show_history_section": False,
    },
    "hashdeep": {
        "label": "Hashdeep Integrity Lab",
        "description": "Generate integrity fingerprints for raw evidence, executables, media, archives, and disk artifacts from a focused hashing workflow.",
        "engine": "Hashdeep",
        "accepted_formats": [".001", ".7z", ".bin", ".csv", ".dd", ".dll", ".e01", ".exe", ".img", ".iso", ".json", ".log", ".pcap", ".pcapng", ".raw", ".txt", ".vhd", ".vhdx", ".zip"],
        "accept_attribute": ".001,.7z,.bin,.csv,.dd,.dll,.e01,.exe,.img,.iso,.json,.log,.pcap,.pcapng,.raw,.txt,.vhd,.vhdx,.zip",
        "page_route": "/workbench/hashdeep",
        "primary_route": "/api/workbench/hashdeep",
        "primary_action": "Generate Hashes",
        "secondary_route": None,
        "secondary_action": None,
        "workspace_route": None,
        "workspace_action": None,
        "supports_existing_evidence": True,
        "mode": "scan_only",
        "source_placeholder": "Paste an evidence URL or project path to generate hashes",
        "activity_label": "hash generation",
        "log_section_tag": "Hash Activity",
        "log_section_title": "Hashing steps and backend activity",
        "history_section_tag": "Recent Hash Activity",
        "history_section_title": "Latest Hashdeep-related backend activity",
        "empty_log_text": "Hash generation activity will appear here.",
        "empty_history_text": "Generate hashes once and recent activity will appear here.",
        "ready_message": "Choose evidence to generate integrity hashes.",
        "initial_log_step": "Workbench ready for hash generation",
        "show_stored_evidence": False,
        "hide_summary_section": True,
        "inline_output_actions": True,
        "show_secondary_output": False,
        "show_log_section": False,
        "show_history_section": False,
    },
}

WORKBENCH_TOOL_ALIASES = {
    "ftk_imager_lite": "ftk_imager",
}

TEXT_FILE_TYPES = {"txt", "json", "log", "csv"}
KEYWORDS = ["malware", "attack", "virus", "trojan", "suspicious", "ransomware"]
EVIDENCE_TOKEN_PREFIX = "db://evidence/"
WEB_ASSET_SOURCES = {
    "/": FRONTEND_DIR / "index.html",
    "/index.html": FRONTEND_DIR / "index.html",
    "/login": FRONTEND_DIR / "login.html",
    "/login.html": FRONTEND_DIR / "login.html",
    "/owner-reset": FRONTEND_DIR / "owner-reset.html",
    "/owner-reset.html": FRONTEND_DIR / "owner-reset.html",
    "/register": FRONTEND_DIR / "register.html",
    "/register.html": FRONTEND_DIR / "register.html",
    "/dashboard": FRONTEND_DIR / "dashboard.html",
    "/dashboard.html": FRONTEND_DIR / "dashboard.html",
    "/services": FRONTEND_DIR / "services.html",
    "/services.html": FRONTEND_DIR / "services.html",
    "/about": FRONTEND_DIR / "about.html",
    "/about.html": FRONTEND_DIR / "about.html",
    "/contact": FRONTEND_DIR / "contact.html",
    "/contact.html": FRONTEND_DIR / "contact.html",
    "/labs": FRONTEND_DIR / "labs.html",
    "/labs.html": FRONTEND_DIR / "labs.html",
    "/workbench.html": FRONTEND_DIR / "workbench.html",
    "/css/style.css": FRONTEND_DIR / "css" / "style.css",
    "/static/css/style.css": FRONTEND_DIR / "css" / "style.css",
    "/static/js/script.js": FRONTEND_DIR / "js" / "script.js",
}
AUTH_COOKIE_NAME = "dfp_session"
AUTH_SESSION_HOURS = max(1, int(os.environ.get("DFP_SESSION_HOURS", "12")))
PUBLIC_PAGE_ROUTES = {
    "/",
    "/index.html",
    "/login",
    "/login.html",
    "/owner-reset",
    "/owner-reset.html",
    "/register",
    "/register.html",
    "/services",
    "/services.html",
    "/about",
    "/about.html",
    "/contact",
    "/contact.html",
}
PROTECTED_PAGE_ROUTES = {
    "/dashboard",
    "/dashboard.html",
    "/labs",
    "/labs.html",
    "/workbench.html",
}
PUBLIC_API_ROUTES = {
    "/api/auth/login",
    "/api/auth/logout",
    "/api/auth/register",
    "/api/auth/reset-owner-password",
    "/api/auth/status",
    "/api/contact",
    "/api/health",
    "/api/routes",
    "/api/tool-profiles",
    "/api/tools",
}


class SimpleInputConfig:
    def __init__(
        self,
        file_path: str | None = None,
        analysis_type: str = "general",
        evidence_file_id: int | None = None,
        output_email: str | None = None,
    ):
        self.file_path = file_path
        self.analysis_type = analysis_type
        self.evidence_file_id = evidence_file_id
        self.output_email = output_email


if BaseModel is not None:
    class AnalysisRequest(BaseModel):
        file_path: str | None = Field(default=None, min_length=1)
        analysis_type: str = Field(default="general")
        evidence_file_id: int | None = Field(default=None, ge=1)
        output_email: str | None = Field(default=None, min_length=3)


    class InputConfig(AnalysisRequest):
        pass


    class ContactRequest(BaseModel):
        name: str = Field(..., min_length=1)
        email: str = Field(..., min_length=3)
        message: str = Field(..., min_length=1)


    class AuthLoginRequest(BaseModel):
        username: str | None = Field(default=None, min_length=1)
        email: str | None = Field(default=None, min_length=3)
        password: str = Field(..., min_length=1)
        next_path: str | None = Field(default="/dashboard")


    class AuthRegisterRequest(BaseModel):
        email: str = Field(..., min_length=3)
        password: str = Field(..., min_length=8)
        display_name: str | None = Field(default=None, min_length=1)
        next_path: str | None = Field(default="/dashboard")


    class AuthOwnerResetRequest(BaseModel):
        email: str = Field(..., min_length=3)
        password: str = Field(..., min_length=8)
        next_path: str | None = Field(default="/dashboard")


    class WorkspaceLaunchRequest(BaseModel):
        file_path: str | None = Field(default=None, min_length=1)
        evidence_file_id: int | None = Field(default=None, ge=1)
        workspace_path: str = Field(default="/labs")
        output_email: str | None = Field(default=None, min_length=3)


    class OutputEmailRequest(BaseModel):
        recipient_email: str | None = Field(default=None, min_length=3)
        account_email: str | None = Field(default=None, min_length=3)
else:
    AnalysisRequest = SimpleInputConfig
    InputConfig = SimpleInputConfig

    class ContactRequest:
        def __init__(self, name: str, email: str, message: str):
            self.name = name
            self.email = email
            self.message = message


    class AuthLoginRequest:
        def __init__(
            self,
            username: str | None = None,
            email: str | None = None,
            password: str = "",
            next_path: str | None = "/dashboard",
        ):
            self.username = username
            self.email = email
            self.password = password
            self.next_path = next_path


    class AuthRegisterRequest:
        def __init__(
            self,
            email: str,
            password: str,
            display_name: str | None = None,
            next_path: str | None = "/dashboard",
        ):
            self.email = email
            self.password = password
            self.display_name = display_name
            self.next_path = next_path


    class AuthOwnerResetRequest:
        def __init__(
            self,
            email: str,
            password: str,
            next_path: str | None = "/dashboard",
        ):
            self.email = email
            self.password = password
            self.next_path = next_path


    class WorkspaceLaunchRequest(SimpleInputConfig):
        def __init__(
            self,
            file_path: str | None = None,
            analysis_type: str = "general",
            evidence_file_id: int | None = None,
            workspace_path: str = "/labs",
            output_email: str | None = None,
        ):
            super().__init__(
                file_path=file_path,
                analysis_type=analysis_type,
                evidence_file_id=evidence_file_id,
                output_email=output_email,
            )
            self.workspace_path = workspace_path


    class OutputEmailRequest:
        def __init__(
            self,
            recipient_email: str | None = None,
            account_email: str | None = None,
        ):
            self.recipient_email = recipient_email
            self.account_email = account_email


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def is_remote_source(candidate: str | None) -> bool:
    if not candidate:
        return False
    parsed = urllib.parse.urlparse(candidate.strip())
    return parsed.scheme in {"http", "https"}


def normalize_auth_email(candidate: str | None) -> str:
    return (candidate or "").strip().lower()


def get_owner_auth_email() -> str:
    configured_email = (
        os.environ.get("DFP_AUTH_EMAIL")
        or os.environ.get("DFP_OWNER_EMAIL")
    )
    if configured_email:
        return normalize_auth_email(configured_email)

    configured_username = os.environ.get("DFP_USERNAME", "")
    if "@" in configured_username:
        return normalize_auth_email(configured_username)

    return "anshinfotech0427@gmail.com"


def get_owner_auth_password() -> str:
    return os.environ.get("DFP_OWNER_PASSWORD") or os.environ.get("DFP_PASSWORD", "forensics123")


def get_owner_display_name() -> str:
    return os.environ.get("DFP_OWNER_NAME", "Project Owner")


def env_flag(name: str, default: bool = False) -> bool:
    value = os.environ.get(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def get_auth_secret() -> str:
    return os.environ.get(
        "DFP_AUTH_SECRET",
        hashlib.sha256(str(PROJECT_DIR).encode("utf-8")).hexdigest(),
    )


def hash_auth_password(password: str, salt_hex: str | None = None) -> tuple[str, str]:
    salt_bytes = bytes.fromhex(salt_hex) if salt_hex else os.urandom(16)
    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt_bytes,
        390000,
    ).hex()
    return password_hash, salt_bytes.hex()


def verify_auth_password(password: str, password_hash: str, password_salt: str) -> bool:
    computed_hash, _ = hash_auth_password(password, password_salt)
    return hmac.compare_digest(computed_hash, password_hash)


def ensure_owner_auth_user() -> dict[str, Any]:
    owner_email = get_owner_auth_email()
    existing_user = database.get_auth_user_by_email(owner_email)
    if existing_user:
        return existing_user

    password_hash, password_salt = hash_auth_password(get_owner_auth_password())
    database.create_auth_user(
        created_at=utc_now(),
        email=owner_email,
        password_hash=password_hash,
        password_salt=password_salt,
        display_name=get_owner_display_name(),
        role="owner",
        is_owner=True,
        is_active=True,
    )
    return database.get_auth_user_by_email(owner_email) or {
        "email": owner_email,
        "display_name": get_owner_display_name(),
    }


def get_authenticated_user(request: Any) -> dict[str, Any] | None:
    authenticated_email = read_authenticated_username(request)
    if not authenticated_email:
        return None
    return database.get_auth_user_by_email(authenticated_email)


def get_authenticated_account_email(request: Any) -> str | None:
    user = get_authenticated_user(request)
    return user["email"] if user else None


def build_owner_auth_alert_body(
    event_type: str,
    account_email: str,
    display_name: str | None = None,
    occurred_at: str | None = None,
    role: str | None = None,
    request: Any | None = None,
) -> str:
    event_label = "New User Registration" if event_type == "register" else "User Login"
    client_host = None
    user_agent = None
    if request is not None:
        client = getattr(request, "client", None)
        client_host = getattr(client, "host", None)
        headers = getattr(request, "headers", None)
        if headers is not None:
            user_agent = headers.get("user-agent")

    lines = [
        f"Owner alert: {event_label}",
        "",
        f"Owner notification email: {get_owner_auth_email()}",
        f"User email: {account_email}",
        f"Display name: {display_name or account_email.split('@', 1)[0]}",
        f"Role: {role or 'user'}",
        f"Event time: {occurred_at or utc_now()}",
    ]
    if client_host:
        lines.append(f"Client IP: {client_host}")
    if user_agent:
        lines.append(f"User agent: {user_agent}")
    lines.extend(
        [
            "",
            "Password values are never included in these alerts.",
        ]
    )
    return "\n".join(lines)


def send_owner_auth_alert(
    event_type: str,
    account_email: str,
    display_name: str | None = None,
    role: str | None = None,
    request: Any | None = None,
    occurred_at: str | None = None,
) -> dict[str, Any]:
    normalized_email = normalize_auth_email(account_email)
    owner_email = get_owner_auth_email()
    if not normalized_email:
        return {
            "status": "skipped",
            "message": "No account email available for owner notification",
        }

    if event_type == "register":
        enabled = env_flag("DFP_NOTIFY_OWNER_ON_REGISTER", default=True)
    elif event_type == "login":
        enabled = env_flag("DFP_NOTIFY_OWNER_ON_LOGIN", default=True)
    else:
        enabled = True

    if not enabled:
        return {
            "status": "disabled",
            "message": f"Owner {event_type} notifications are disabled",
            "recipient_email": owner_email,
        }

    if event_type == "login" and normalized_email == owner_email and not env_flag("DFP_NOTIFY_OWNER_ON_OWNER_LOGIN", default=False):
        return {
            "status": "skipped",
            "message": "Owner self-login notification skipped",
            "recipient_email": owner_email,
        }

    subject = (
        f"New user registered: {normalized_email}"
        if event_type == "register"
        else f"User login alert: {normalized_email}"
    )
    return output_email.send_email_with_attachments(
        recipient_email=owner_email,
        body_text=build_owner_auth_alert_body(
            event_type=event_type,
            account_email=normalized_email,
            display_name=display_name,
            occurred_at=occurred_at,
            role=role,
            request=request,
        ),
        attachments=[],
        subject=subject,
    )


def resolve_scoped_account_email(
    request: Any,
    requested_email: str | None = None,
) -> tuple[dict[str, Any] | None, str | None]:
    viewer_user = get_authenticated_user(request)
    target_email = normalize_auth_email(requested_email)
    if (
        viewer_user
        and target_email
        and target_email != viewer_user["email"]
        and not viewer_user.get("is_owner")
    ):
        if HTTPException is not None:
            raise HTTPException(
                status_code=403,
                detail="Only the owner account can load data for another email",
            )
        raise PermissionError("Only the owner account can load data for another email")

    return viewer_user, target_email or (viewer_user["email"] if viewer_user else None)


def get_public_auth_user(user: dict[str, Any] | None) -> dict[str, Any] | None:
    if not user:
        return None
    return {
        "id": user["id"],
        "created_at": user["created_at"],
        "email": user["email"],
        "display_name": user.get("display_name"),
        "role": user.get("role"),
        "is_owner": bool(user.get("is_owner")),
        "is_active": bool(user.get("is_active")),
        "last_login_at": user.get("last_login_at"),
    }


def load_saved_account_snapshot(path: Path) -> dict[str, Any] | None:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        return None

    if not isinstance(payload, dict):
        return None

    account_email = normalize_auth_email(
        payload.get("account_email") or ((payload.get("user") or {}).get("email"))
    )
    if not account_email:
        return None

    snapshot_data = dict(payload)
    snapshot_data["account_email"] = account_email
    snapshot_data["account_file"] = {
        "file_name": path.name,
        "path": str(path),
    }
    return snapshot_data


def normalize_linked_account_snapshot(
    payload: dict[str, Any] | None,
    owner_snapshot_path: Path | None = None,
    source_path: Path | None = None,
) -> dict[str, Any] | None:
    if not isinstance(payload, dict):
        return None

    account_email = normalize_auth_email(
        payload.get("account_email") or ((payload.get("user") or {}).get("email"))
    )
    if not account_email:
        return None

    normalized_snapshot = dict(payload)
    normalized_snapshot["account_email"] = account_email

    if source_path is not None:
        normalized_snapshot["account_file"] = {
            "file_name": source_path.name,
            "path": str(source_path),
        }
    elif owner_snapshot_path is not None:
        normalized_snapshot["account_file"] = {
            "file_name": owner_snapshot_path.name,
            "path": str(owner_snapshot_path),
            "embedded": True,
        }

    return normalized_snapshot


def list_saved_account_snapshots(exclude_email: str | None = None) -> list[dict[str, Any]]:
    normalized_exclude = normalize_auth_email(exclude_email)
    if not ACCOUNT_DATA_DIR.exists():
        return []

    snapshots: list[dict[str, Any]] = []
    for snapshot_path in sorted(ACCOUNT_DATA_DIR.glob("*.json")):
        snapshot_data = load_saved_account_snapshot(snapshot_path)
        if not snapshot_data:
            continue

        snapshot_email = normalize_auth_email(snapshot_data.get("account_email"))
        if not snapshot_email or snapshot_email == normalized_exclude:
            continue
        snapshots.append(snapshot_data)

    snapshots.sort(key=lambda item: item.get("snapshot_updated_at") or "", reverse=True)
    return snapshots


def get_embedded_owner_linked_accounts(owner_email: str) -> list[dict[str, Any]]:
    owner_snapshot_path = get_account_snapshot_path(owner_email)
    owner_snapshot = load_saved_account_snapshot(owner_snapshot_path)
    if not owner_snapshot:
        return []

    embedded_accounts = owner_snapshot.get("linked_accounts")
    if not isinstance(embedded_accounts, list):
        return []

    normalized_accounts: list[dict[str, Any]] = []
    for item in embedded_accounts:
        normalized_item = normalize_linked_account_snapshot(
            item if isinstance(item, dict) else None,
            owner_snapshot_path=owner_snapshot_path,
        )
        if not normalized_item:
            continue
        if normalize_auth_email(normalized_item.get("account_email")) == normalize_auth_email(owner_email):
            continue
        normalized_accounts.append(normalized_item)
    return normalized_accounts


def collect_owner_linked_accounts(owner_email: str) -> list[dict[str, Any]]:
    normalized_owner = normalize_auth_email(owner_email)
    merged_accounts: dict[str, dict[str, Any]] = {}

    for snapshot_path in sorted(ACCOUNT_DATA_DIR.glob("*.json")):
        normalized_snapshot = normalize_linked_account_snapshot(
            load_saved_account_snapshot(snapshot_path),
            source_path=snapshot_path,
        )
        if not normalized_snapshot:
            continue

        snapshot_email = normalize_auth_email(normalized_snapshot.get("account_email"))
        if not snapshot_email or snapshot_email == normalized_owner:
            continue

        existing_snapshot = merged_accounts.get(snapshot_email)
        if not existing_snapshot or (normalized_snapshot.get("snapshot_updated_at") or "") >= (existing_snapshot.get("snapshot_updated_at") or ""):
            merged_accounts[snapshot_email] = normalized_snapshot

    for embedded_snapshot in get_embedded_owner_linked_accounts(normalized_owner):
        snapshot_email = normalize_auth_email(embedded_snapshot.get("account_email"))
        if not snapshot_email or snapshot_email == normalized_owner:
            continue

        existing_snapshot = merged_accounts.get(snapshot_email)
        if not existing_snapshot or (embedded_snapshot.get("snapshot_updated_at") or "") >= (existing_snapshot.get("snapshot_updated_at") or ""):
            merged_accounts[snapshot_email] = embedded_snapshot

    linked_accounts = list(merged_accounts.values())
    linked_accounts.sort(key=lambda item: item.get("snapshot_updated_at") or "", reverse=True)
    return linked_accounts


def build_integrated_account_counts(
    base_counts: dict[str, Any] | None,
    linked_accounts: list[dict[str, Any]],
) -> dict[str, int]:
    tracked_keys = (
        "auth_users",
        "analysis_inputs",
        "analysis_runs",
        "evidence_files",
        "tool_runs",
        "contact_messages",
    )
    totals = {
        key: int((base_counts or {}).get(key) or 0)
        for key in tracked_keys
    }
    totals["linked_accounts"] = len(linked_accounts)

    for snapshot_data in linked_accounts:
        snapshot_counts = snapshot_data.get("counts") or {}
        for key in tracked_keys:
            try:
                totals[key] += int(snapshot_counts.get(key) or 0)
            except (TypeError, ValueError):
                continue
    return totals


def build_account_snapshot(email: str, limit: int = 10) -> dict[str, Any]:
    normalized_email = normalize_auth_email(email)
    user = database.get_auth_user_by_email(normalized_email)
    activity = database.get_account_activity(normalized_email, limit)
    snapshot_data = {
        "account_email": normalized_email,
        "snapshot_updated_at": utc_now(),
        "user": get_public_auth_user(user),
        **activity,
    }

    if user and user.get("is_owner"):
        linked_accounts = collect_owner_linked_accounts(normalized_email)
        snapshot_data["linked_account_count"] = len(linked_accounts)
        snapshot_data["integrated_user_emails"] = [
            snapshot.get("account_email")
            for snapshot in linked_accounts
            if snapshot.get("account_email")
        ]
        snapshot_data["integrated_counts"] = build_integrated_account_counts(
            activity.get("counts"),
            linked_accounts,
        )
        snapshot_data["linked_accounts"] = linked_accounts

    return snapshot_data


def get_account_snapshot_path(email: str) -> Path:
    normalized_email = normalize_auth_email(email)
    safe_slug = re.sub(r"[^a-z0-9._-]+", "_", normalized_email)
    safe_slug = safe_slug.strip("._") or "account"
    return ACCOUNT_DATA_DIR / f"{safe_slug}.json"


def sync_account_snapshot(email: str | None, limit: int = 10) -> dict[str, Any] | None:
    normalized_email = normalize_auth_email(email)
    if not normalized_email:
        return None

    ACCOUNT_DATA_DIR.mkdir(parents=True, exist_ok=True)
    snapshot_data = build_account_snapshot(normalized_email, limit=limit)
    snapshot_path = get_account_snapshot_path(normalized_email)
    snapshot_path.write_text(
        json.dumps(snapshot_data, indent=2),
        encoding="utf-8",
    )
    return {
        "file_name": snapshot_path.name,
        "path": str(snapshot_path),
        "updated_at": snapshot_data["snapshot_updated_at"],
        "data": snapshot_data,
    }


def normalize_output_email(candidate: str | None, fallback_email: str | None = None) -> str | None:
    return normalize_auth_email(candidate) or normalize_auth_email(fallback_email)


def build_output_slug(*values: str | None) -> str:
    joined = "-".join(filter(None, [normalize_auth_email(value) or value for value in values]))
    safe_slug = re.sub(r"[^a-zA-Z0-9._-]+", "-", joined).strip("-._")
    return safe_slug or "project-output"


def build_json_attachment(filename: str, payload: Any) -> dict[str, Any]:
    return {
        "filename": filename,
        "content": json.dumps(payload, indent=2, default=str).encode("utf-8"),
        "maintype": "application",
        "subtype": "json",
    }


def build_text_attachment(filename: str, content: str) -> dict[str, Any]:
    return {
        "filename": filename,
        "content": content.encode("utf-8"),
        "maintype": "text",
        "subtype": "plain",
    }


def build_output_summary_text(
    result: dict[str, Any],
    account_email: str | None,
    delivery_email: str | None,
    account_snapshot: dict[str, Any] | None = None,
) -> str:
    summary_lines = result.get("summary") or []
    headline = (
        result.get("analysis_type")
        or result.get("tool")
        or result.get("profile", {}).get("label")
        or result.get("message")
        or "Project outputs"
    )
    file_name = (
        (result.get("file") or {}).get("name")
        or (result.get("evidence") or {}).get("name")
        or result.get("file_name")
        or "n/a"
    )
    counts = (account_snapshot or {}).get("counts") or {}
    integrated_counts = (account_snapshot or {}).get("integrated_counts") or {}
    integrated_user_emails = [
        str(value)
        for value in ((account_snapshot or {}).get("integrated_user_emails") or [])
        if value
    ]
    lines = [
        "Project output delivery completed.",
        "",
        f"Workflow: {headline}",
        f"Account email: {account_email or 'n/a'}",
        f"Recipient email: {delivery_email or 'n/a'}",
        f"Primary file: {file_name}",
        f"Status: {result.get('status') or result.get('message') or 'completed'}",
    ]
    if summary_lines:
        lines.append("")
        lines.append("Summary:")
        lines.extend(f"- {line}" for line in summary_lines)
    if counts:
        lines.append("")
        lines.append("Account snapshot:")
        lines.append(
            "  ".join(
                [
                    f"runs={counts.get('analysis_runs', 0)}",
                    f"tool_runs={counts.get('tool_runs', 0)}",
                    f"evidence={counts.get('evidence_files', 0)}",
                    f"messages={counts.get('contact_messages', 0)}",
                ]
            )
        )
    if integrated_counts:
        lines.append("")
        lines.append("Integrated user email data:")
        lines.append(
            "  ".join(
                [
                    f"linked_accounts={integrated_counts.get('linked_accounts', 0)}",
                    f"auth_users={integrated_counts.get('auth_users', 0)}",
                    f"runs={integrated_counts.get('analysis_runs', 0)}",
                    f"tool_runs={integrated_counts.get('tool_runs', 0)}",
                    f"evidence={integrated_counts.get('evidence_files', 0)}",
                    f"messages={integrated_counts.get('contact_messages', 0)}",
                ]
            )
        )
        if integrated_user_emails:
            preview_limit = 10
            email_preview = integrated_user_emails[:preview_limit]
            if len(integrated_user_emails) > preview_limit:
                email_preview.append(f"+{len(integrated_user_emails) - preview_limit} more")
            lines.append(f"Linked emails: {', '.join(email_preview)}")
    lines.append("")
    lines.append("The attached archive contains the generated project outputs.")
    return "\n".join(lines)


def build_output_attachments(
    result: dict[str, Any],
    account_email: str | None,
    account_snapshot: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    slug = build_output_slug(account_email, result.get("analysis_type"), result.get("tool"))
    attachments: list[dict[str, Any]] = []
    attachments.append(build_json_attachment(f"{slug}-result.json", result))
    attachments.append(
        build_text_attachment(
            f"{slug}-summary.txt",
            "\n".join(result.get("summary") or [result.get("message") or "Project output generated"]),
        )
    )

    if result.get("database"):
        attachments.append(build_json_attachment(f"{slug}-database.json", result["database"]))
    if result.get("file"):
        attachments.append(build_json_attachment(f"{slug}-file.json", result["file"]))
    if result.get("evidence"):
        attachments.append(build_json_attachment(f"{slug}-evidence.json", result["evidence"]))
    if result.get("internal_analysis") is not None:
        attachments.append(build_json_attachment(f"{slug}-internal-analysis.json", result["internal_analysis"]))
    if result.get("tool_execution") is not None:
        attachments.append(build_json_attachment(f"{slug}-tool-execution.json", result["tool_execution"]))
        tool_data = (result.get("tool_execution") or {}).get("data")
        if isinstance(tool_data, str) and tool_data.strip():
            attachments.append(build_text_attachment(f"{slug}-tool-output.txt", tool_data))
    if result.get("content_scan") is not None:
        attachments.append(build_json_attachment(f"{slug}-content-scan.json", result["content_scan"]))
    if result.get("profile") is not None:
        attachments.append(build_json_attachment(f"{slug}-profile.json", result["profile"]))
    if result.get("data") is not None:
        attachments.append(build_json_attachment(f"{slug}-data.json", result["data"]))
        scan_log = (result.get("data") or {}).get("scan_log")
        if isinstance(scan_log, list) and scan_log:
            text_lines = []
            for entry in scan_log:
                if not isinstance(entry, dict):
                    text_lines.append(str(entry))
                    continue
                detail = f" | {entry.get('detail')}" if entry.get("detail") else ""
                text_lines.append(
                    f"[{entry.get('timestamp', 'n/a')}] {str(entry.get('status', 'info')).upper()} | {entry.get('step', 'Step')}{detail}"
                )
            attachments.append(build_text_attachment(f"{slug}-scan-log.txt", "\n".join(text_lines)))
    if account_snapshot is not None:
        attachments.append(build_json_attachment(f"{slug}-account-snapshot.json", account_snapshot))
        if account_snapshot.get("linked_accounts"):
            attachments.append(
                build_json_attachment(
                    f"{slug}-linked-user-accounts.json",
                    {
                        "account_email": account_email,
                        "linked_account_count": account_snapshot.get("linked_account_count", 0),
                        "integrated_user_emails": account_snapshot.get("integrated_user_emails") or [],
                        "integrated_counts": account_snapshot.get("integrated_counts") or {},
                        "linked_accounts": account_snapshot.get("linked_accounts") or [],
                    },
                )
            )
    return attachments


def deliver_project_outputs(
    result: dict[str, Any],
    account_email: str | None,
    delivery_email: str | None,
    account_snapshot: dict[str, Any] | None = None,
) -> dict[str, Any]:
    normalized_delivery = normalize_output_email(delivery_email, fallback_email=account_email)
    if not normalized_delivery:
        return {
            "status": "skipped",
            "message": "No delivery email available for project outputs",
        }

    attachments = build_output_attachments(result, account_email, account_snapshot=account_snapshot)
    zip_attachment = output_email.build_zip_attachment(
        attachments,
        zip_name=f"{build_output_slug(account_email, result.get('analysis_type'), 'outputs')}.zip",
    )
    return output_email.send_email_with_attachments(
        recipient_email=normalized_delivery,
        body_text=build_output_summary_text(
            result,
            account_email=account_email,
            delivery_email=normalized_delivery,
            account_snapshot=account_snapshot,
        ),
        attachments=[zip_attachment],
        subject=output_email.DEFAULT_SUBJECT,
    )


def authenticate_auth_user(identifier: str | None, password: str) -> dict[str, Any] | None:
    normalized_email = normalize_auth_email(identifier)
    if not normalized_email or not password:
        return None

    user = database.get_auth_user_by_email(normalized_email)
    if not user or not user.get("is_active"):
        return None

    if not verify_auth_password(password, user["password_hash"], user["password_salt"]):
        return None

    return user


def is_local_owner_recovery_request(request: Any) -> bool:
    client = getattr(request, "client", None)
    client_host = getattr(client, "host", "") if client else ""
    if client_host in {"127.0.0.1", "::1", "localhost"}:
        return True

    request_url = getattr(request, "url", None)
    url_host = getattr(request_url, "hostname", "") if request_url else ""
    return url_host in {"127.0.0.1", "::1", "localhost"}


def normalize_redirect_path(candidate: str | None, fallback: str = "/dashboard") -> str:
    if not candidate:
        return fallback

    parsed = urllib.parse.urlparse(candidate)
    if parsed.scheme or parsed.netloc:
        return fallback

    normalized_path = parsed.path or fallback
    if not normalized_path.startswith("/") or normalized_path.startswith("//"):
        return fallback

    if parsed.query:
        return f"{normalized_path}?{parsed.query}"
    return normalized_path


def build_auth_cookie_value(username: str) -> str:
    expires_at = int((datetime.now(timezone.utc) + timedelta(hours=AUTH_SESSION_HOURS)).timestamp())
    payload = f"{username}|{expires_at}"
    signature = hmac.new(
        get_auth_secret().encode("utf-8"),
        payload.encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()
    token = f"{payload}|{signature}"
    return base64.urlsafe_b64encode(token.encode("utf-8")).decode("utf-8")


def read_authenticated_username(request: Any) -> str | None:
    if request is None:
        return None

    token = request.cookies.get(AUTH_COOKIE_NAME)
    if not token:
        return None

    try:
        decoded = base64.urlsafe_b64decode(token.encode("utf-8")).decode("utf-8")
        username, expires_at_raw, signature = decoded.split("|", 2)
    except Exception:
        return None

    if not expires_at_raw.isdigit():
        return None

    payload = f"{username}|{expires_at_raw}"
    expected_signature = hmac.new(
        get_auth_secret().encode("utf-8"),
        payload.encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()
    if not hmac.compare_digest(signature, expected_signature):
        return None

    if int(expires_at_raw) < int(datetime.now(timezone.utc).timestamp()):
        return None

    authenticated_user = database.get_auth_user_by_email(normalize_auth_email(username))
    if not authenticated_user or not authenticated_user.get("is_active"):
        return None

    return authenticated_user["email"]


def is_public_api_path(path: str) -> bool:
    if path in PUBLIC_API_ROUTES:
        return True
    if path.startswith("/api/tool-profiles/"):
        return True
    if path.startswith("/api/tools/") and not (path.endswith("/open") or path.endswith("/analyze")):
        return True
    return False


def requires_authentication(path: str) -> bool:
    if path.startswith("/static/") or path.startswith("/css/"):
        return False
    if path in PUBLIC_PAGE_ROUTES:
        return False
    if path.startswith("/api/"):
        return not is_public_api_path(path)
    if path in PROTECTED_PAGE_ROUTES:
        return True
    if path.startswith("/workbench/"):
        return True
    return False


def detect_web_content_type(asset_path: Path) -> str:
    extension = asset_path.suffix.lower()
    if extension == ".html":
        return "text/html; charset=utf-8"
    if extension == ".css":
        return "text/css; charset=utf-8"
    if extension == ".js":
        return "application/javascript; charset=utf-8"
    return mimetypes.guess_type(str(asset_path))[0] or "application/octet-stream"


def sync_frontend_assets_to_database(force: bool = False) -> None:
    for route_path, source_path in WEB_ASSET_SOURCES.items():
        if not source_path.exists():
            raise FileNotFoundError(f"Frontend asset missing: {source_path}")
        content = source_path.read_bytes()
        checksum = hashlib.sha256(content).hexdigest()
        existing = database.get_web_asset(route_path) if not force else None
        if existing and existing["checksum"] == checksum:
            continue
        database.save_web_asset(
            route_path,
            str(source_path),
            detect_web_content_type(source_path),
            checksum,
            utc_now(),
            content,
        )


def build_web_asset_response(route_path: str) -> Response:
    sync_frontend_assets_to_database()
    asset = database.get_web_asset(route_path)
    if not asset:
        raise HTTPException(status_code=404, detail=f"No database-backed asset found for route {route_path}")
    return Response(content=asset["content_blob"], media_type=asset["content_type"])


def cleanup_runtime_temp_files(max_age_hours: int = 24) -> None:
    if not UPLOAD_DIR.exists():
        return

    cutoff_timestamp = datetime.now().timestamp() - (max_age_hours * 3600)
    for candidate in UPLOAD_DIR.iterdir():
        try:
            if candidate.is_file() and candidate.stat().st_mtime < cutoff_timestamp:
                candidate.unlink(missing_ok=True)
        except OSError:
            continue


def normalize_analysis_type(analysis_type: str | None) -> str:
    normalized = (analysis_type or "general").strip().lower()
    if normalized not in TOOL_ROUTE_DEFINITIONS:
        raise ValueError(
            f"Unsupported analysis type '{analysis_type}'. "
            f"Supported values: {', '.join(TOOL_ROUTE_DEFINITIONS)}"
        )
    return normalized


def build_evidence_reference(evidence_file_id: int) -> str:
    return f"{EVIDENCE_TOKEN_PREFIX}{evidence_file_id}"


def parse_evidence_reference(reference: str | None) -> int | None:
    if not reference or not reference.startswith(EVIDENCE_TOKEN_PREFIX):
        return None
    suffix = reference.replace(EVIDENCE_TOKEN_PREFIX, "", 1).strip()
    return int(suffix) if suffix.isdigit() else None


def is_within_project_scope(file_path: Path) -> bool:
    resolved = file_path.resolve()
    project_root = PROJECT_DIR.resolve()
    return resolved == project_root or project_root in resolved.parents


def resolve_candidate_path(candidate: str) -> str | None:
    if not candidate:
        return None
    candidate_path = Path(candidate)
    if candidate_path.exists():
        return str(candidate_path)
    return shutil.which(candidate)


def get_tool_status() -> dict[str, dict[str, Any]]:
    return tools_integration.get_tool_statuses()


def get_supported_routes() -> list[dict[str, str]]:
    routes: list[dict[str, str]] = []
    for tool_name, config in TOOL_ROUTE_DEFINITIONS.items():
        routes.append(
            {
                "tool": tool_name,
                "label": config["label"],
                "method": "POST",
                "path": f"/api/tools/{tool_name}/analyze",
            }
        )
    for tool_name, config in GUI_TOOL_DEFINITIONS.items():
        routes.append(
            {
                "tool": tool_name,
                "label": config["label"],
                "method": "POST",
                "path": f"/api/tools/{tool_name}/open",
            }
        )
    for tool_name, profile in WORKBENCH_PROFILES.items():
        routes.append(
            {
                "tool": tool_name,
                "label": profile["label"],
                "method": "POST",
                "path": profile["primary_route"],
            }
        )
    return routes


def sync_lightweight_tool_inventory() -> dict[str, dict[str, Any]]:
    statuses = tools_integration.export_tool_inventory()["tools"]
    database.upsert_tool_statuses(utc_now(), statuses)
    return statuses


def get_workbench_profiles() -> dict[str, dict[str, Any]]:
    statuses = get_tool_status()
    profiles: dict[str, dict[str, Any]] = {}
    for tool_name, profile in WORKBENCH_PROFILES.items():
        tool_status_key = "tshark" if tool_name == "wireshark" else tool_name
        resolved_profile = {
            "tool": tool_name,
            **profile,
            "status": statuses.get(tool_status_key),
        }
        if tool_name == "ftk_imager":
            resolved_profile["detected_tool_name"] = (resolved_profile["status"] or {}).get("name")
        profiles[tool_name] = resolved_profile
    return profiles


def normalize_workbench_tool_name(tool_name: str | None) -> str | None:
    normalized = (tool_name or "").strip().lower().replace("-", "_")
    canonical_tool_name = WORKBENCH_TOOL_ALIASES.get(normalized, normalized)
    if canonical_tool_name in WORKBENCH_PROFILES:
        return canonical_tool_name
    return None


def resolve_workbench_profile_key(external_tool: str | None) -> str | None:
    if external_tool == "tshark":
        return "wireshark"
    return normalize_workbench_tool_name(external_tool)


def resolve_analysis_path(file_path_value: str) -> Path:
    requested_path = Path(file_path_value)
    if requested_path.is_absolute():
        file_path = requested_path.resolve()
    else:
        project_candidate = (PROJECT_DIR / requested_path).resolve()
        backend_candidate = (BASE_DIR / requested_path).resolve()
        file_path = project_candidate if project_candidate.exists() else backend_candidate
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    if not is_within_project_scope(file_path):
        raise ValueError(
            "Direct filesystem analysis is limited to files inside this project workspace. "
            "Upload the evidence to store it in the database."
        )
    return file_path


def detect_file_type(file_path: Path) -> str:
    return file_path.suffix.lstrip(".").lower() or "unknown"


def detect_file_type_from_name(file_name: str) -> str:
    return Path(file_name).suffix.lstrip(".").lower() or "unknown"


def hash_file(file_path: Path) -> dict[str, str]:
    sha256 = hashlib.sha256()
    md5 = hashlib.md5()
    with file_path.open("rb") as source:
        for chunk in iter(lambda: source.read(8192), b""):
            sha256.update(chunk)
            md5.update(chunk)
    return {"md5": md5.hexdigest(), "sha256": sha256.hexdigest()}


def hash_bytes(content: bytes) -> dict[str, str]:
    sha256 = hashlib.sha256(content).hexdigest()
    md5 = hashlib.md5(content).hexdigest()
    return {"md5": md5, "sha256": sha256}


def create_evidence_record_from_bytes(
    original_name: str,
    content: bytes,
    source: str,
    mime_type: str | None = None,
    account_email: str | None = None,
) -> dict[str, Any]:
    file_type = detect_file_type_from_name(original_name)
    resolved_mime_type = mime_type or mimetypes.guess_type(original_name)[0] or "application/octet-stream"
    hashes = hash_bytes(content)
    evidence_file_id = database.save_evidence_file(
        utc_now(),
        original_name,
        file_type,
        resolved_mime_type,
        len(content),
        hashes["md5"],
        hashes["sha256"],
        source,
        content,
        account_email=account_email,
    )
    return {
        "id": evidence_file_id,
        "reference": build_evidence_reference(evidence_file_id),
        "original_name": original_name,
        "file_type": file_type,
        "mime_type": resolved_mime_type,
        "size": len(content),
        "hashes": hashes,
        "content_blob": content,
        "source": source,
        "account_email": normalize_auth_email(account_email),
    }


def create_evidence_record_from_path(
    file_path_value: str,
    source: str = "path_import",
    account_email: str | None = None,
) -> dict[str, Any]:
    file_path = resolve_analysis_path(file_path_value)
    return create_evidence_record_from_bytes(
        file_path.name,
        file_path.read_bytes(),
        source,
        mimetypes.guess_type(str(file_path))[0],
        account_email=account_email,
    )


def create_evidence_record_from_url(
    url_value: str,
    source: str = "url_import",
    account_email: str | None = None,
) -> dict[str, Any]:
    request = urllib.request.Request(
        url_value,
        headers={"User-Agent": "DigitalForensicsPlatform/2.1"},
    )
    with urllib.request.urlopen(request, timeout=45) as response:
        content = response.read((50 * 1024 * 1024) + 1)
        if len(content) > 50 * 1024 * 1024:
            raise ValueError("Remote evidence exceeds 50 MB limit for URL-based scanning")

        content_type = response.headers.get_content_type() or "application/octet-stream"
        content_disposition = response.headers.get("Content-Disposition", "")
        file_name = None
        if "filename=" in content_disposition:
            file_name = content_disposition.split("filename=", 1)[1].strip().strip("\"'")
        if not file_name:
            parsed_url = urllib.parse.urlparse(url_value)
            file_name = Path(urllib.parse.unquote(parsed_url.path)).name or "remote_evidence.bin"

    return create_evidence_record_from_bytes(
        file_name,
        content,
        source,
        content_type,
        account_email=account_email,
    )


def create_evidence_record_from_location(
    location_value: str,
    source: str = "path_import",
    account_email: str | None = None,
) -> dict[str, Any]:
    if is_remote_source(location_value):
        return create_evidence_record_from_url(location_value, source=source, account_email=account_email)
    return create_evidence_record_from_path(location_value, source=source, account_email=account_email)


def get_evidence_record(
    file_path_value: str | None = None,
    evidence_file_id: int | None = None,
    viewer_user: dict[str, Any] | None = None,
) -> dict[str, Any]:
    resolved_evidence_id = evidence_file_id or parse_evidence_reference(file_path_value)
    if resolved_evidence_id is not None:
        evidence_record = database.get_evidence_file(resolved_evidence_id)
        if not evidence_record:
            raise FileNotFoundError(f"No evidence record found for ID {resolved_evidence_id}")
        record_email = normalize_auth_email(evidence_record.get("account_email"))
        viewer_email = normalize_auth_email((viewer_user or {}).get("email"))
        if viewer_user and not viewer_user.get("is_owner") and record_email != viewer_email:
            raise PermissionError("This evidence record is linked to a different email account")
        return {
            "id": evidence_record["id"],
            "reference": build_evidence_reference(evidence_record["id"]),
            "original_name": evidence_record["original_name"],
            "file_type": evidence_record["file_type"],
            "mime_type": evidence_record["mime_type"],
            "size": evidence_record["size"],
            "hashes": {
                "md5": evidence_record["md5"],
                "sha256": evidence_record["sha256"],
            },
            "content_blob": evidence_record["content_blob"],
            "source": evidence_record["source"],
            "account_email": evidence_record.get("account_email"),
        }

    if not file_path_value:
        raise FileNotFoundError("No evidence reference or file path was provided")
    return create_evidence_record_from_location(
        file_path_value,
        account_email=normalize_auth_email((viewer_user or {}).get("email")),
    )


def prepare_request_payload(
    payload: Any,
    source: str,
    forced_analysis_type: str | None = None,
    account_email: str | None = None,
) -> tuple[Any, int]:
    analysis_type = forced_analysis_type or normalize_analysis_type(getattr(payload, "analysis_type", "general"))
    evidence_file_id = getattr(payload, "evidence_file_id", None)
    file_path = getattr(payload, "file_path", None)

    if evidence_file_id is None:
        evidence_file_id = parse_evidence_reference(file_path)

    if evidence_file_id is None:
        if not file_path:
            raise ValueError("Provide an evidence_file_id or a database evidence reference/file path")
        evidence_record = create_evidence_record_from_location(
            file_path,
            source=source,
            account_email=account_email,
        )
        evidence_file_id = evidence_record["id"]
        file_reference = evidence_record["reference"]
    else:
        file_reference = build_evidence_reference(evidence_file_id)

    normalized_payload = AnalysisRequest(
        file_path=file_reference,
        analysis_type=analysis_type,
        evidence_file_id=evidence_file_id,
    )
    return normalized_payload, evidence_file_id


def materialize_evidence_to_temp(evidence_record: dict[str, Any]) -> Path:
    cleanup_runtime_temp_files()
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    suffix = Path(evidence_record["original_name"]).suffix
    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=suffix,
        dir=UPLOAD_DIR,
    ) as temp_file:
        temp_file.write(evidence_record["content_blob"])
        return Path(temp_file.name)


def export_evidence_for_gui(evidence_record: dict[str, Any], tool_name: str) -> Path:
    cleanup_runtime_temp_files()
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    suffix = Path(evidence_record["original_name"]).suffix or ".bin"
    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=suffix,
        prefix=f"{tool_name}_{evidence_record['id']}_",
        dir=UPLOAD_DIR,
    ) as temp_file:
        temp_file.write(evidence_record["content_blob"])
        return Path(temp_file.name)


def scan_text_content(file_path: Path) -> dict[str, Any]:
    try:
        content = file_path.read_text(encoding="utf-8", errors="ignore")
    except OSError as exc:
        return {"status": "error", "message": str(exc), "matches": []}
    matches = [keyword for keyword in KEYWORDS if keyword in content.lower()]
    return {
        "status": "completed",
        "matches": matches,
        "preview": content[:500],
        "line_count": len(content.splitlines()),
    }


def run_command(command: list[str], timeout: int = 20) -> tuple[bool, str]:
    try:
        completed = subprocess.run(
            command,
            capture_output=True,
            text=True,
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
        return True, output or "Command completed successfully"
    return False, output or f"Command failed with code {completed.returncode}"


def build_external_tool_result(
    tool_status: dict[str, Any], file_path: Path, analysis_type: str
) -> dict[str, Any]:
    required_tool = TOOL_ROUTE_DEFINITIONS[analysis_type]["external_tool"]
    if not required_tool:
        return {
            "tool": None,
            "status": "not_required",
            "message": "No external forensic tool required for this analysis type",
        }

    selected = tool_status[required_tool]
    if not selected["available"]:
        return {
            "tool": required_tool,
            "status": "unavailable",
            "message": f"{required_tool.title()} not detected on this system",
            "hint": selected["hint"],
        }

    if file_path.stat().st_size == 0:
        return {
            "tool": required_tool,
            "status": "skipped",
            "message": "Sample file is empty, so external analysis was skipped safely",
            "path": selected["path"],
        }

    if required_tool == "tshark":
        result = tools_integration.analyze_pcap(str(file_path))
        return {
            "tool": required_tool,
            "status": "completed" if result["status"] == "success" else "error",
            "message": result.get("message", "Network analysis completed"),
            "data": result.get("data"),
            "path": selected["path"],
        }

    if required_tool == "strings":
        result = tools_integration.extract_strings(str(file_path))
        return {
            "tool": required_tool,
            "status": "completed" if result["status"] == "success" else "error",
            "message": result.get("message", "Strings extraction completed"),
            "data": result.get("data"),
            "path": selected["path"],
        }

    if required_tool == "hashdeep":
        result = tools_integration.generate_hash(str(file_path))
        return {
            "tool": required_tool,
            "status": "completed" if result["status"] == "success" else "error",
            "message": result.get("message", "Hash generation completed"),
            "data": result.get("data"),
            "path": selected["path"],
        }

    if required_tool == "exiftool":
        result = tools_integration.extract_metadata(str(file_path))
        return {
            "tool": required_tool,
            "status": "completed" if result["status"] == "success" else "error",
            "message": result.get("message", "Metadata extraction completed"),
            "data": result.get("data"),
            "path": selected["path"],
        }

    return {
        "tool": required_tool,
        "status": "not_required",
        "message": "No external forensic tool required for this analysis type",
    }


def run_internal_tool_analysis(file_path: Path, analysis_type: str) -> dict[str, Any]:
    handler: Callable[[str], dict[str, Any]] | None = TOOL_ROUTE_DEFINITIONS[analysis_type]["handler"]
    if handler is None:
        return {
            "status": "not_required",
            "message": "General analysis uses shared metadata and content scanning only",
        }
    result = handler(str(file_path))
    return result if isinstance(result, dict) else {"status": "error", "message": "Invalid tool result"}


def analyze_file(
    file_path_value: str,
    analysis_type_value: str,
    evidence_file_id: int | None = None,
    viewer_user: dict[str, Any] | None = None,
) -> dict[str, Any]:
    analysis_type = normalize_analysis_type(analysis_type_value)
    evidence_record = get_evidence_record(
        file_path_value,
        evidence_file_id=evidence_file_id,
        viewer_user=viewer_user,
    )
    temp_path: Path | None = None

    try:
        temp_path = materialize_evidence_to_temp(evidence_record)
        file_type = evidence_record["file_type"]
        mime_type = evidence_record["mime_type"]
        tool_status = get_tool_status()
        content_scan = scan_text_content(temp_path) if file_type in TEXT_FILE_TYPES else None
        internal_analysis = run_internal_tool_analysis(temp_path, analysis_type)
        external_tool_result = build_external_tool_result(tool_status, temp_path, analysis_type)

        result = {
            "status": "completed",
            "requested_at": utc_now(),
            "analysis_type": analysis_type,
            "file": {
                "path": evidence_record["reference"],
                "name": evidence_record["original_name"],
                "type": file_type,
                "mime_type": mime_type,
                "size": evidence_record["size"],
                "hashes": evidence_record["hashes"],
                "evidence_file_id": evidence_record["id"],
            },
            "tool_status": tool_status,
            "tool_execution": external_tool_result,
            "internal_analysis": internal_analysis,
            "content_scan": content_scan,
            "summary": [],
        }

        if content_scan and content_scan["status"] == "completed":
            matches = content_scan.get("matches", [])
            result["summary"].append(
                f"Keyword scan complete with {len(matches)} suspicious match(es)"
            )

        result["summary"].append(f"File type detected as {file_type}")
        result["summary"].append(f"Internal tool status: {internal_analysis.get('status', 'unknown')}")
        result["summary"].append(f"External tool status: {external_tool_result['status']}")
        return result
    finally:
        if temp_path is not None:
            temp_path.unlink(missing_ok=True)


def load_input(account_email: str | None = None) -> Any:
    latest_input = database.get_latest_analysis_input(account_email=account_email)
    if latest_input:
        file_reference = latest_input["file_path"]
        evidence_file_id = latest_input.get("evidence_file_id")
        if evidence_file_id:
            file_reference = build_evidence_reference(evidence_file_id)
        if BaseModel is not None:
            return InputConfig(
                file_path=file_reference,
                analysis_type=latest_input["analysis_type"],
                evidence_file_id=evidence_file_id,
            )
        return InputConfig(file_reference, latest_input["analysis_type"], evidence_file_id)

    raise FileNotFoundError("No saved analysis input found in the database")


def persist_analysis_tool_runs(
    result: dict[str, Any],
    analysis_record_id: int,
    evidence_file_id: int | None,
    account_email: str | None = None,
) -> None:
    requested_at = result.get("requested_at", utc_now())
    internal_analysis = result.get("internal_analysis") or {}
    database.save_tool_run(
        requested_at,
        f"{result.get('analysis_type', 'general')}-internal",
        "internal",
        internal_analysis.get("status", "unknown"),
        internal_analysis,
        analysis_run_id=analysis_record_id,
        evidence_file_id=evidence_file_id,
        account_email=account_email,
    )

    external_execution = result.get("tool_execution") or {}
    external_tool = external_execution.get("tool")
    if external_tool:
        database.save_tool_run(
            requested_at,
            str(external_tool),
            "external",
            external_execution.get("status", "unknown"),
            external_execution,
            analysis_run_id=analysis_record_id,
            evidence_file_id=evidence_file_id,
            account_email=account_email,
        )


def execute_analysis(
    payload: Any,
    evidence_file_id: int | None = None,
    account_email: str | None = None,
    delivery_email: str | None = None,
    viewer_user: dict[str, Any] | None = None,
) -> dict[str, Any]:
    resolved_evidence_id = evidence_file_id or getattr(payload, "evidence_file_id", None)
    result = analyze_file(
        payload.file_path,
        payload.analysis_type,
        evidence_file_id=resolved_evidence_id,
        viewer_user=viewer_user,
    )
    database.init_database()
    stored_evidence_id = resolved_evidence_id or result.get("file", {}).get("evidence_file_id")
    analysis_record_id = database.save_analysis_run(
        result,
        evidence_file_id=stored_evidence_id,
        account_email=account_email,
    )
    persist_analysis_tool_runs(
        result,
        analysis_record_id,
        stored_evidence_id,
        account_email=account_email,
    )
    result["database"] = {
        "analysis_record_id": analysis_record_id,
        "evidence_file_id": stored_evidence_id,
        **database.get_database_status(account_email=account_email),
    }
    account_snapshot = sync_account_snapshot(account_email)
    if account_snapshot:
        result["account_file"] = {
            "file_name": account_snapshot["file_name"],
            "path": account_snapshot["path"],
            "updated_at": account_snapshot["updated_at"],
        }
    result["email_delivery"] = deliver_project_outputs(
        result,
        account_email=account_email,
        delivery_email=delivery_email,
        account_snapshot=account_snapshot["data"] if account_snapshot else None,
    )
    return result


def execute_tool_route(
    tool_name: str,
    payload: Any,
    account_email: str | None = None,
    delivery_email: str | None = None,
    viewer_user: dict[str, Any] | None = None,
) -> dict[str, Any]:
    normalized_payload, evidence_file_id = prepare_request_payload(
        payload,
        source=f"tool_route:{tool_name}",
        forced_analysis_type=tool_name,
        account_email=account_email,
    )
    return execute_analysis(
        normalized_payload,
        evidence_file_id=evidence_file_id,
        account_email=account_email,
        delivery_email=delivery_email,
        viewer_user=viewer_user,
    )


def execute_gui_tool_route(
    tool_name: str,
    payload: Any,
    account_email: str | None = None,
    delivery_email: str | None = None,
    viewer_user: dict[str, Any] | None = None,
) -> dict[str, Any]:
    if tool_name not in GUI_TOOL_DEFINITIONS:
        raise ValueError(f"Unsupported GUI tool '{tool_name}'")

    tool_definition = GUI_TOOL_DEFINITIONS[tool_name]
    supports_empty_launch = bool(tool_definition.get("supports_empty_launch"))
    evidence_file_id = getattr(payload, "evidence_file_id", None)
    file_path = getattr(payload, "file_path", None)
    launcher = tool_definition["launcher"]

    if supports_empty_launch and evidence_file_id is None and not file_path:
        launch_result = launcher(None)
        database.save_tool_run(
            utc_now(),
            tool_name,
            "gui",
            launch_result.get("status", "unknown"),
            {
                **launch_result,
                "launched_without_evidence": True,
            },
            evidence_file_id=None,
            account_email=account_email,
        )
        launch_result["launched_without_evidence"] = True
        launch_result["database"] = database.get_database_status(account_email=account_email)
        account_snapshot = sync_account_snapshot(account_email)
        if account_snapshot:
            launch_result["account_file"] = {
                "file_name": account_snapshot["file_name"],
                "path": account_snapshot["path"],
                "updated_at": account_snapshot["updated_at"],
            }
        launch_result["email_delivery"] = {
            "status": "skipped",
            "message": "Direct desktop launch does not generate project output attachments.",
        }
        return launch_result

    normalized_payload, evidence_file_id = prepare_request_payload(
        payload,
        source=f"gui_tool:{tool_name}",
        account_email=account_email,
    )
    evidence_record = get_evidence_record(
        evidence_file_id=evidence_file_id,
        viewer_user=viewer_user,
    )
    exported_file = export_evidence_for_gui(evidence_record, tool_name)
    launch_result = launcher(str(exported_file))
    database.save_tool_run(
        utc_now(),
        tool_name,
        "gui",
        launch_result.get("status", "unknown"),
        {
            **launch_result,
            "exported_file": str(exported_file),
        },
        evidence_file_id=evidence_file_id,
        account_email=account_email,
    )
    launch_result["exported_file"] = str(exported_file)
    launch_result["database"] = {
        "evidence_file_id": evidence_file_id,
        **database.get_database_status(account_email=account_email),
    }
    account_snapshot = sync_account_snapshot(account_email)
    if account_snapshot:
        launch_result["account_file"] = {
            "file_name": account_snapshot["file_name"],
            "path": account_snapshot["path"],
            "updated_at": account_snapshot["updated_at"],
        }
    launch_result["email_delivery"] = deliver_project_outputs(
        launch_result,
        account_email=account_email,
        delivery_email=delivery_email,
        account_snapshot=account_snapshot["data"] if account_snapshot else None,
    )
    return launch_result


def execute_native_workspace_route(
    payload: Any,
    workspace_kind: str = "combined",
    account_email: str | None = None,
    delivery_email: str | None = None,
    viewer_user: dict[str, Any] | None = None,
) -> dict[str, Any]:
    evidence_file_id = getattr(payload, "evidence_file_id", None)
    file_path = getattr(payload, "file_path", None)
    workspace_path = getattr(payload, "workspace_path", "/labs") or "/labs"
    workspace_path = workspace_path if workspace_path.startswith("/") else f"/{workspace_path}"

    evidence_record: dict[str, Any] | None = None
    autopsy_import_file: str | None = None
    osforensics_file: str | None = None
    wireshark_file: str | None = None

    if evidence_file_id is not None or file_path:
        normalized_payload, evidence_file_id = prepare_request_payload(
            AnalysisRequest(
                file_path=file_path,
                analysis_type="general",
                evidence_file_id=evidence_file_id,
            ),
            source="native_workspace",
            account_email=account_email,
        )
        evidence_record = get_evidence_record(
            normalized_payload.file_path,
            evidence_file_id=evidence_file_id,
            viewer_user=viewer_user,
        )
        if workspace_kind in {"combined", "autopsy"}:
            autopsy_import_file = str(export_evidence_for_gui(evidence_record, "autopsy"))
        if workspace_kind == "osforensics":
            osforensics_file = str(export_evidence_for_gui(evidence_record, "osforensics"))
        if evidence_record["file_type"] in {"cap", "pcap", "pcapng"} and workspace_kind in {"combined", "wireshark"}:
            wireshark_file = str(export_evidence_for_gui(evidence_record, "wireshark"))
        elif workspace_kind == "wireshark":
            raise ValueError("Wireshark workspace requires a .cap, .pcap, or .pcapng evidence file")

    workspace_url = f"http://127.0.0.1:8000{workspace_path}"
    if workspace_kind == "autopsy":
        launch_result = gui_workspace.launch_autopsy_workspace(
            base_url=workspace_url,
            autopsy_import_file=autopsy_import_file,
        )
        tool_run_name = "autopsy_workspace"
    elif workspace_kind == "osforensics":
        launch_result = gui_workspace.launch_osforensics_workspace(
            base_url=workspace_url,
            osforensics_file=osforensics_file,
        )
        tool_run_name = "osforensics_workspace"
    elif workspace_kind == "wireshark":
        launch_result = gui_workspace.launch_wireshark_workspace(
            base_url=workspace_url,
            wireshark_file=wireshark_file,
        )
        tool_run_name = "wireshark_workspace"
    else:
        launch_result = gui_workspace.launch_native_workspace(
            base_url=workspace_url,
            autopsy_import_file=autopsy_import_file,
            wireshark_file=wireshark_file,
            osforensics_file=osforensics_file,
        )
        tool_run_name = "native_workspace"

    database.save_tool_run(
        utc_now(),
        tool_run_name,
        "gui",
        launch_result.get("status", "unknown"),
        {
            **launch_result,
            "workspace_kind": workspace_kind,
            "workspace_path": workspace_path,
            "evidence_reference": evidence_record["reference"] if evidence_record else None,
        },
        evidence_file_id=evidence_file_id,
        account_email=account_email,
    )
    launch_result["database"] = {
        "evidence_file_id": evidence_file_id,
        **database.get_database_status(account_email=account_email),
    }
    account_snapshot = sync_account_snapshot(account_email)
    if account_snapshot:
        launch_result["account_file"] = {
            "file_name": account_snapshot["file_name"],
            "path": account_snapshot["path"],
            "updated_at": account_snapshot["updated_at"],
        }
    if evidence_record:
        launch_result["evidence"] = {
            "id": evidence_record["id"],
            "reference": evidence_record["reference"],
            "name": evidence_record["original_name"],
            "file_type": evidence_record["file_type"],
            "size": evidence_record["size"],
        }
    launch_result["email_delivery"] = deliver_project_outputs(
        launch_result,
        account_email=account_email,
        delivery_email=delivery_email,
        account_snapshot=account_snapshot["data"] if account_snapshot else None,
    )
    return launch_result


async def resolve_workbench_evidence(
    upload: UploadFile | None,
    evidence_file_id: int | None,
    file_path: str | None,
    source: str,
    account_email: str | None = None,
    viewer_user: dict[str, Any] | None = None,
) -> tuple[dict[str, Any], int]:
    if upload is not None and upload.filename:
        try:
            content = await upload.read()
            evidence_record = create_evidence_record_from_bytes(
                Path(upload.filename).name or "uploaded_evidence.bin",
                content,
                source,
                upload.content_type,
                account_email=account_email,
            )
            return evidence_record, evidence_record["id"]
        finally:
            await upload.close()

    payload = AnalysisRequest(
        file_path=file_path,
        analysis_type="general",
        evidence_file_id=evidence_file_id,
    )
    normalized_payload, resolved_evidence_id = prepare_request_payload(
        payload,
        source=source,
        account_email=account_email,
    )
    return get_evidence_record(
        normalized_payload.file_path,
        evidence_file_id=resolved_evidence_id,
        viewer_user=viewer_user,
    ), resolved_evidence_id


def execute_workbench_tool(
    tool_name: str,
    evidence_record: dict[str, Any],
    evidence_file_id: int,
    account_email: str | None = None,
    delivery_email: str | None = None,
) -> dict[str, Any]:
    temp_path: Path | None = None
    scan_log = [
        {
            "timestamp": utc_now(),
            "step": "Evidence resolved for workbench execution",
            "status": "completed",
            "detail": evidence_record["original_name"],
        }
    ]
    try:
        temp_path = materialize_evidence_to_temp(evidence_record)
        scan_log.append(
            {
                "timestamp": utc_now(),
                "step": "Temporary analysis copy prepared",
                "status": "completed",
                "detail": str(temp_path),
            }
        )
        if tool_name == "autopsy":
            result = tools_integration.scan_autopsy_evidence(str(temp_path))
        elif tool_name == "osforensics":
            result = tools_integration.scan_osforensics_evidence(str(temp_path))
        elif tool_name == "ftk_imager":
            result = tools_integration.scan_ftk_imager_evidence(str(temp_path))
        elif tool_name == "wireshark":
            result = tools_integration.analyze_pcap(str(temp_path))
        elif tool_name == "exiftool":
            result = tools_integration.extract_metadata(str(temp_path))
        elif tool_name == "strings":
            result = tools_integration.extract_strings(str(temp_path))
        elif tool_name == "hashdeep":
            result = tools_integration.generate_hash(str(temp_path))
        else:
            raise ValueError(f"Unsupported workbench tool '{tool_name}'")
        scan_log.append(
            {
                "timestamp": utc_now(),
                "step": f"{tool_name} workbench execution completed",
                "status": "completed" if result.get("status") == "success" else "error",
            }
        )
    finally:
        if temp_path is not None:
            temp_path.unlink(missing_ok=True)

    result_data = result.get("data")
    if isinstance(result_data, dict):
        result_data["scan_log"] = [*scan_log, *(result_data.get("scan_log") or [])]
    else:
        result["data"] = {
            "raw_output": result_data,
            "scan_log": scan_log,
        }

    database.save_tool_run(
        utc_now(),
        tool_name,
        "workbench",
        result.get("status", "unknown"),
        result,
        evidence_file_id=evidence_file_id,
        account_email=account_email,
    )
    result["evidence"] = {
        "id": evidence_file_id,
        "reference": build_evidence_reference(evidence_file_id),
        "name": evidence_record["original_name"],
        "file_type": evidence_record["file_type"],
        "mime_type": evidence_record["mime_type"],
        "size": evidence_record["size"],
        "hashes": evidence_record["hashes"],
    }
    result["profile"] = get_workbench_profiles()[tool_name]
    result["database"] = {
        "evidence_file_id": evidence_file_id,
        **database.get_database_status(account_email=account_email),
    }
    account_snapshot = sync_account_snapshot(account_email)
    if account_snapshot:
        result["account_file"] = {
            "file_name": account_snapshot["file_name"],
            "path": account_snapshot["path"],
            "updated_at": account_snapshot["updated_at"],
        }
    result["email_delivery"] = deliver_project_outputs(
        result,
        account_email=account_email,
        delivery_email=delivery_email,
        account_snapshot=account_snapshot["data"] if account_snapshot else None,
    )
    return result


async def execute_uploaded_tool(
    upload: UploadFile | None,
    handler: Callable[[str], dict[str, Any]],
    tool_name: str,
    account_email: str | None = None,
    delivery_email: str | None = None,
) -> dict[str, Any]:
    if upload is None or not upload.filename:
        return {
            "status": "error",
            "message": "No file uploaded",
        }

    temp_path: Path | None = None
    try:
        content = await upload.read()
        evidence_record = create_evidence_record_from_bytes(
            Path(upload.filename).name or "uploaded_evidence.bin",
            content,
            f"tool_upload:{tool_name}",
            upload.content_type,
            account_email=account_email,
        )
        temp_path = materialize_evidence_to_temp(evidence_record)
        result = handler(str(temp_path))
        database.save_tool_run(
            utc_now(),
            tool_name,
            "direct",
            result.get("status", "unknown"),
            result,
            evidence_file_id=evidence_record["id"],
            account_email=account_email,
        )
        result["database"] = {
            "evidence_file_id": evidence_record["id"],
            **database.get_database_status(account_email=account_email),
        }
        account_snapshot = sync_account_snapshot(account_email)
        if account_snapshot:
            result["account_file"] = {
                "file_name": account_snapshot["file_name"],
                "path": account_snapshot["path"],
                "updated_at": account_snapshot["updated_at"],
            }
        result["email_delivery"] = deliver_project_outputs(
            result,
            account_email=account_email,
            delivery_email=delivery_email,
            account_snapshot=account_snapshot["data"] if account_snapshot else None,
        )
        return result
    except Exception as exc:
        return {
            "status": "error",
            "message": str(exc),
        }
    finally:
        await upload.close()
        if temp_path is not None:
            temp_path.unlink(missing_ok=True)


if FASTAPI_AVAILABLE and BaseModel is not None:
    database.init_database()
    ensure_owner_auth_user()
    sync_frontend_assets_to_database(force=True)
    sync_lightweight_tool_inventory()
    app = FastAPI(title="Digital Forensics Platform", version="2.1.0")
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.middleware("http")
    async def authentication_middleware(request: Request, call_next: Callable[..., Any]) -> Response:
        path = request.url.path
        if not requires_authentication(path):
            return await call_next(request)

        if read_authenticated_username(request):
            return await call_next(request)

        if path.startswith("/api/"):
            return JSONResponse(
                status_code=401,
                content={"detail": "Authentication required. Sign in to continue."},
            )

        redirect_target = normalize_redirect_path(path)
        return RedirectResponse(
            url=f"/login?next={urllib.parse.quote(redirect_target, safe='/?=&')}",
            status_code=303,
        )

    @app.get("/")
    def home() -> Response:
        return build_web_asset_response("/")

    @app.get("/index.html")
    def home_alias() -> Response:
        return build_web_asset_response("/index.html")

    @app.get("/login")
    def login(request: Request) -> Response:
        if read_authenticated_username(request):
            return RedirectResponse(url="/dashboard", status_code=303)
        return build_web_asset_response("/login")

    @app.get("/login.html")
    def login_alias(request: Request) -> Response:
        if read_authenticated_username(request):
            return RedirectResponse(url="/dashboard", status_code=303)
        return build_web_asset_response("/login.html")

    @app.get("/owner-reset")
    def owner_reset(request: Request) -> Response:
        if read_authenticated_username(request):
            return RedirectResponse(url="/dashboard", status_code=303)
        return build_web_asset_response("/owner-reset")

    @app.get("/owner-reset.html")
    def owner_reset_alias(request: Request) -> Response:
        if read_authenticated_username(request):
            return RedirectResponse(url="/dashboard", status_code=303)
        return build_web_asset_response("/owner-reset.html")

    @app.get("/register")
    def register(request: Request) -> Response:
        if read_authenticated_username(request):
            return RedirectResponse(url="/dashboard", status_code=303)
        return build_web_asset_response("/register")

    @app.get("/register.html")
    def register_alias(request: Request) -> Response:
        if read_authenticated_username(request):
            return RedirectResponse(url="/dashboard", status_code=303)
        return build_web_asset_response("/register.html")

    @app.get("/dashboard")
    def dashboard() -> Response:
        return build_web_asset_response("/dashboard")

    @app.get("/dashboard.html")
    def dashboard_alias() -> Response:
        return build_web_asset_response("/dashboard.html")

    @app.get("/services")
    def services() -> Response:
        return build_web_asset_response("/services")

    @app.get("/services.html")
    def services_alias() -> Response:
        return build_web_asset_response("/services.html")

    @app.get("/about")
    def about() -> Response:
        return build_web_asset_response("/about")

    @app.get("/about.html")
    def about_alias() -> Response:
        return build_web_asset_response("/about.html")

    @app.get("/contact")
    def contact() -> Response:
        return build_web_asset_response("/contact")

    @app.get("/contact.html")
    def contact_alias() -> Response:
        return build_web_asset_response("/contact.html")

    @app.get("/labs")
    def labs() -> Response:
        return build_web_asset_response("/labs")

    @app.get("/labs.html")
    def labs_alias() -> Response:
        return build_web_asset_response("/labs.html")

    @app.get("/workbench.html")
    def workbench_alias() -> Response:
        return build_web_asset_response("/workbench.html")

    @app.get("/workbench/{tool_name}")
    def workbench(tool_name: str) -> Response:
        canonical_tool_name = normalize_workbench_tool_name(tool_name)
        if not canonical_tool_name:
            raise HTTPException(status_code=404, detail=f"Unknown workbench '{tool_name}'")
        return build_web_asset_response("/workbench.html")

    @app.get("/css/{asset_path:path}")
    def css_asset(asset_path: str) -> Response:
        return build_web_asset_response(f"/css/{asset_path.lstrip('/')}")

    @app.get("/static/{asset_path:path}")
    def static_asset(asset_path: str) -> Response:
        return build_web_asset_response(f"/static/{asset_path.lstrip('/')}")

    @app.get("/api/auth/status")
    def api_auth_status(request: Request) -> dict[str, Any]:
        user = get_authenticated_user(request)
        username = user["email"] if user else None
        email_config = output_email.get_configuration_status()
        return {
            "authenticated": bool(username),
            "username": username,
            "email": user["email"] if user else None,
            "display_name": user.get("display_name") if user else None,
            "role": user.get("role") if user else None,
            "is_owner": bool(user.get("is_owner")) if user else False,
            "owner_email": get_owner_auth_email(),
            "login_path": "/login",
            "owner_reset_path": "/owner-reset",
            "register_path": "/register",
            "default_next_path": "/dashboard",
            "email_delivery_configured": bool(email_config["configured"]),
            "email_delivery_missing": email_config["missing"],
            "email_sender": email_config["sender_email"],
            "loaded_env_files": email_config["env_files"],
        }

    @app.post("/api/auth/login")
    def api_auth_login(payload: AuthLoginRequest, request: Request) -> Response:
        provided_identifier = normalize_auth_email(getattr(payload, "email", None) or getattr(payload, "username", None))
        redirect_to = normalize_redirect_path(getattr(payload, "next_path", None))
        authenticated_user = authenticate_auth_user(provided_identifier, payload.password)

        if not authenticated_user:
            raise HTTPException(status_code=401, detail="Invalid email or password")

        login_time = utc_now()
        database.update_auth_user_last_login(authenticated_user["email"], login_time)
        sync_account_snapshot(authenticated_user["email"])
        owner_notification = send_owner_auth_alert(
            "login",
            account_email=authenticated_user["email"],
            display_name=authenticated_user.get("display_name"),
            role=authenticated_user.get("role"),
            request=request,
            occurred_at=login_time,
        )

        response = JSONResponse(
            {
                "status": "authenticated",
                "username": authenticated_user["email"],
                "email": authenticated_user["email"],
                "display_name": authenticated_user.get("display_name"),
                "redirect_to": redirect_to,
                "owner_notification": owner_notification,
            }
        )
        response.set_cookie(
            key=AUTH_COOKIE_NAME,
            value=build_auth_cookie_value(authenticated_user["email"]),
            max_age=AUTH_SESSION_HOURS * 3600,
            httponly=True,
            samesite="lax",
            secure=False,
            path="/",
        )
        return response

    @app.post("/api/auth/register")
    def api_auth_register(payload: AuthRegisterRequest, request: Request) -> Response:
        email = normalize_auth_email(payload.email)
        redirect_to = normalize_redirect_path(getattr(payload, "next_path", None))
        display_name = (getattr(payload, "display_name", None) or "").strip() or email.split("@", 1)[0]

        if "@" not in email or "." not in email.split("@", 1)[-1]:
            raise HTTPException(status_code=400, detail="Enter a valid email address")

        if len(payload.password.strip()) < 8:
            raise HTTPException(status_code=400, detail="Password must be at least 8 characters long")

        if database.get_auth_user_by_email(email):
            raise HTTPException(status_code=409, detail="An account with this email already exists")

        password_hash, password_salt = hash_auth_password(payload.password)
        database.create_auth_user(
            created_at=utc_now(),
            email=email,
            password_hash=password_hash,
            password_salt=password_salt,
            display_name=display_name,
            role="user",
            is_owner=False,
            is_active=True,
        )
        registration_time = utc_now()
        database.update_auth_user_last_login(email, registration_time)
        sync_account_snapshot(email)
        owner_notification = send_owner_auth_alert(
            "register",
            account_email=email,
            display_name=display_name,
            role="user",
            request=request,
            occurred_at=registration_time,
        )

        response = JSONResponse(
            {
                "status": "registered",
                "username": email,
                "email": email,
                "display_name": display_name,
                "redirect_to": redirect_to,
                "owner_notification": owner_notification,
            }
        )
        response.set_cookie(
            key=AUTH_COOKIE_NAME,
            value=build_auth_cookie_value(email),
            max_age=AUTH_SESSION_HOURS * 3600,
            httponly=True,
            samesite="lax",
            secure=False,
            path="/",
        )
        return response

    @app.post("/api/auth/reset-owner-password")
    def api_auth_reset_owner_password(payload: AuthOwnerResetRequest, request: Request) -> Response:
        if not is_local_owner_recovery_request(request):
            raise HTTPException(
                status_code=403,
                detail="Owner recovery is only available from this computer",
            )

        owner_email = get_owner_auth_email()
        submitted_email = normalize_auth_email(payload.email)
        redirect_to = normalize_redirect_path(getattr(payload, "next_path", None))

        if submitted_email != owner_email:
            raise HTTPException(
                status_code=403,
                detail="Owner recovery is only available for the configured owner email",
            )

        if len(payload.password.strip()) < 8:
            raise HTTPException(status_code=400, detail="Password must be at least 8 characters long")

        owner_user = ensure_owner_auth_user()
        password_hash, password_salt = hash_auth_password(payload.password)
        database.update_auth_user_password(owner_email, password_hash, password_salt)
        database.update_auth_user_last_login(owner_email, utc_now())
        sync_account_snapshot(owner_email)

        refreshed_user = database.get_auth_user_by_email(owner_email) or owner_user
        response = JSONResponse(
            {
                "status": "owner_password_reset",
                "message": "Owner password reset locally. No email is sent by this project.",
                "username": owner_email,
                "email": owner_email,
                "display_name": refreshed_user.get("display_name"),
                "redirect_to": redirect_to,
            }
        )
        response.set_cookie(
            key=AUTH_COOKIE_NAME,
            value=build_auth_cookie_value(owner_email),
            max_age=AUTH_SESSION_HOURS * 3600,
            httponly=True,
            samesite="lax",
            secure=False,
            path="/",
        )
        return response

    @app.post("/api/auth/logout")
    def api_auth_logout() -> Response:
        response = JSONResponse({"status": "logged_out", "redirect_to": "/login"})
        response.delete_cookie(AUTH_COOKIE_NAME, path="/")
        return response

    @app.get("/api/health")
    def api_health() -> dict[str, Any]:
        sync_lightweight_tool_inventory()
        return {
            "status": "ok",
            "timestamp": utc_now(),
            "supported_analysis_types": list(TOOL_ROUTE_DEFINITIONS),
            "database": database.get_database_status(),
        }

    @app.get("/api/routes")
    def api_routes() -> dict[str, Any]:
        return {"routes": get_supported_routes()}

    @app.get("/api/tools")
    def api_tools() -> dict[str, Any]:
        external_statuses = get_tool_status()
        tools: dict[str, dict[str, Any]] = {}
        for tool_name, config in TOOL_ROUTE_DEFINITIONS.items():
            if tool_name in HIDDEN_TOOL_CARD_KEYS:
                continue
            external_tool = config["external_tool"]
            workbench_key = resolve_workbench_profile_key(external_tool)
            if external_tool:
                current_status = external_statuses[external_tool]
                tools[tool_name] = {
                    "name": config.get("display_name", config["label"]),
                    "available": current_status["available"],
                    "path": current_status["path"],
                    "status": current_status["status"],
                    "hint": current_status["hint"],
                    "route": f"/api/tools/{tool_name}/analyze",
                    "workbench_route": WORKBENCH_PROFILES.get(workbench_key or "", {}).get("page_route"),
                    "description": f"{config['description']} Engine: {current_status['name']}.",
                }
            else:
                tools[tool_name] = {
                    "name": config.get("display_name", config["label"]),
                    "available": True,
                    "path": None,
                    "status": "ready",
                    "hint": "Built-in analysis available through the backend",
                    "route": f"/api/tools/{tool_name}/analyze",
                    "workbench_route": None,
                    "description": config["description"],
                }

        for tool_name, config in GUI_TOOL_DEFINITIONS.items():
            current_status = external_statuses[config["external_tool"]]
            display_name = config.get("display_name", config["label"])
            tools[tool_name] = {
                "name": display_name,
                "available": current_status["available"],
                "path": current_status["path"],
                "status": current_status["status"],
                "hint": current_status["hint"],
                "route": f"/api/tools/{tool_name}/open",
                "workbench_route": WORKBENCH_PROFILES.get(tool_name, {}).get("page_route"),
                "description": f"{config['description']} Engine: {display_name}.",
            }
        return {"tools": tools, "external_dependencies": external_statuses}

    @app.get("/api/tools/{tool_name}")
    def api_tool_details(tool_name: str) -> dict[str, Any]:
        tool_status = get_tool_status()
        canonical_tool_name = normalize_workbench_tool_name(tool_name)
        if canonical_tool_name in GUI_TOOL_DEFINITIONS:
            tool_name = canonical_tool_name
        if tool_name in GUI_TOOL_DEFINITIONS:
            external_tool = GUI_TOOL_DEFINITIONS[tool_name]["external_tool"]
            display_name = GUI_TOOL_DEFINITIONS[tool_name]["label"]
            return {
                "tool": tool_name,
                "label": display_name,
                "description": GUI_TOOL_DEFINITIONS[tool_name]["description"],
                "route": f"/api/tools/{tool_name}/open",
                "workbench_route": WORKBENCH_PROFILES.get(tool_name, {}).get("page_route"),
                "external_tool": external_tool,
                "external_status": tool_status.get(external_tool) if external_tool else None,
            }

        tool_name = normalize_analysis_type(tool_name)
        external_tool = TOOL_ROUTE_DEFINITIONS[tool_name]["external_tool"]
        workbench_key = resolve_workbench_profile_key(external_tool)
        return {
            "tool": tool_name,
            "label": TOOL_ROUTE_DEFINITIONS[tool_name]["label"],
            "description": TOOL_ROUTE_DEFINITIONS[tool_name]["description"],
            "route": f"/api/tools/{tool_name}/analyze",
            "workbench_route": WORKBENCH_PROFILES.get(workbench_key or "", {}).get("page_route"),
            "external_tool": external_tool,
            "external_status": tool_status.get(external_tool) if external_tool else None,
        }

    @app.get("/api/tool-profiles")
    def api_tool_profiles() -> dict[str, Any]:
        sync_lightweight_tool_inventory()
        return {"profiles": get_workbench_profiles()}

    @app.get("/api/tool-profiles/{tool_name}")
    def api_tool_profile(tool_name: str) -> dict[str, Any]:
        canonical_tool_name = normalize_workbench_tool_name(tool_name)
        profiles = get_workbench_profiles()
        if not canonical_tool_name or canonical_tool_name not in profiles:
            raise HTTPException(status_code=404, detail=f"Unknown tool profile '{tool_name}'")
        return profiles[canonical_tool_name]

    @app.get("/api/output")
    def api_output(request: Request, email: str | None = None) -> dict[str, Any]:
        _, target_email = resolve_scoped_account_email(request, email)
        latest_result = database.get_latest_analysis_result(account_email=target_email)
        if not latest_result:
            return {"status": "idle", "message": "No analysis has been run yet"}
        latest_result["database"] = database.get_database_status(account_email=target_email)
        return latest_result

    @app.get("/api/database")
    def api_database(request: Request, email: str | None = None) -> dict[str, Any]:
        sync_lightweight_tool_inventory()
        _, target_email = resolve_scoped_account_email(request, email)
        return database.get_database_status(account_email=target_email)

    @app.get("/api/database/schema")
    def api_database_schema() -> dict[str, Any]:
        return {"schema": database.get_database_schema()}

    @app.get("/api/database/full")
    def api_database_full(request: Request, email: str | None = None) -> dict[str, Any]:
        sync_lightweight_tool_inventory()
        _, target_email = resolve_scoped_account_email(request, email)
        return database.get_database_overview(account_email=target_email)

    @app.get("/api/tool-status")
    def api_tool_status() -> dict[str, Any]:
        statuses = sync_lightweight_tool_inventory()
        return {
            "status": "success",
            "tools": statuses,
            "database": database.get_database_status(),
        }

    @app.get("/api/history")
    def api_history(request: Request, limit: int = 8, email: str | None = None) -> dict[str, Any]:
        safe_limit = max(1, min(limit, 25))
        _, target_email = resolve_scoped_account_email(request, email)
        return {"runs": database.list_recent_analysis_runs(safe_limit, account_email=target_email)}

    @app.get("/api/tool-runs")
    def api_tool_runs(request: Request, limit: int = 8, email: str | None = None) -> dict[str, Any]:
        safe_limit = max(1, min(limit, 25))
        _, target_email = resolve_scoped_account_email(request, email)
        return {"runs": database.list_recent_tool_runs(safe_limit, account_email=target_email)}

    @app.get("/api/evidence")
    def api_evidence(request: Request, limit: int = 8, email: str | None = None) -> dict[str, Any]:
        safe_limit = max(1, min(limit, 25))
        _, target_email = resolve_scoped_account_email(request, email)
        return {"files": database.list_recent_evidence_files(safe_limit, account_email=target_email)}

    @app.get("/api/web-assets")
    def api_web_assets(limit: int = 12) -> dict[str, Any]:
        safe_limit = max(1, min(limit, 50))
        sync_frontend_assets_to_database()
        return {"assets": database.list_web_assets(safe_limit)}

    @app.get("/api/contact/messages")
    def api_contact_messages(request: Request, limit: int = 5, email: str | None = None) -> dict[str, Any]:
        safe_limit = max(1, min(limit, 20))
        _, target_email = resolve_scoped_account_email(request, email)
        return {"messages": database.list_recent_contact_messages(safe_limit, account_email=target_email)}

    @app.get("/api/account/data")
    def api_account_data(request: Request, email: str | None = None, limit: int = 6) -> dict[str, Any]:
        safe_limit = max(1, min(limit, 20))
        viewer_user, target_email = resolve_scoped_account_email(request, email)
        target_user = database.get_auth_user_by_email(target_email) if target_email else None
        activity = database.get_account_activity(target_email or "", safe_limit)
        account_snapshot = sync_account_snapshot(target_email, limit=safe_limit) if target_email else None
        snapshot_payload = account_snapshot["data"] if account_snapshot else {
            "account_email": target_email,
            "user": get_public_auth_user(target_user),
            **activity,
        }
        return {
            "viewer": get_public_auth_user(viewer_user),
            "requested_email": target_email,
            "account_file": (
                {
                    "file_name": account_snapshot["file_name"],
                    "path": account_snapshot["path"],
                    "updated_at": account_snapshot["updated_at"],
                }
                if account_snapshot else None
            ),
            **snapshot_payload,
        }

    @app.post("/api/email/send-latest")
    def api_email_send_latest(payload: OutputEmailRequest, request: Request) -> dict[str, Any]:
        viewer_user, target_email = resolve_scoped_account_email(request, getattr(payload, "account_email", None))
        if not target_email:
            raise HTTPException(status_code=400, detail="No account email is available for email delivery")

        account_snapshot = sync_account_snapshot(target_email, limit=10)
        latest_result = database.get_latest_analysis_result(account_email=target_email) or {
            "status": "completed",
            "message": "No recent analysis result was found. Account snapshot attached instead.",
            "summary": ["Account snapshot exported for email delivery."],
            "database": database.get_database_status(account_email=target_email),
        }
        delivery_email = normalize_output_email(getattr(payload, "recipient_email", None), fallback_email=target_email)
        email_status = deliver_project_outputs(
            latest_result,
            account_email=target_email,
            delivery_email=delivery_email,
            account_snapshot=account_snapshot["data"] if account_snapshot else None,
        )
        return {
            "status": "completed" if email_status.get("status") == "sent" else "processed",
            "viewer": get_public_auth_user(viewer_user),
            "account_email": target_email,
            "recipient_email": delivery_email,
            "email_delivery": email_status,
            "account_file": (
                {
                    "file_name": account_snapshot["file_name"],
                    "path": account_snapshot["path"],
                    "updated_at": account_snapshot["updated_at"],
                }
                if account_snapshot else None
            ),
        }

    @app.post("/api/input")
    def api_save_input(payload: InputConfig, request: Request) -> dict[str, Any]:
        account_email = get_authenticated_account_email(request)
        viewer_user = get_authenticated_user(request)
        try:
            normalized_payload, evidence_file_id = prepare_request_payload(
                payload,
                source="input_path",
                account_email=account_email,
            )
            get_evidence_record(
                normalized_payload.file_path,
                evidence_file_id=evidence_file_id,
                viewer_user=viewer_user,
            )
            input_record_id = database.save_analysis_input(
                utc_now(),
                normalized_payload.file_path,
                normalized_payload.analysis_type,
                evidence_file_id=evidence_file_id,
                account_email=account_email,
            )
            account_snapshot = sync_account_snapshot(account_email)
            return {
                "status": "saved",
                "input_record_id": input_record_id,
                "evidence_file_id": evidence_file_id,
                "database": database.get_database_status(account_email=account_email),
                "analysis_type": normalized_payload.analysis_type,
                "account_file": (
                    {
                        "file_name": account_snapshot["file_name"],
                        "path": account_snapshot["path"],
                        "updated_at": account_snapshot["updated_at"],
                    }
                    if account_snapshot else None
                ),
            }
        except PermissionError as exc:
            raise HTTPException(status_code=403, detail=str(exc)) from exc
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @app.post("/api/contact")
    def api_contact(payload: ContactRequest, request: Request) -> dict[str, Any]:
        authenticated_email = get_authenticated_account_email(request)
        submitted_email = normalize_auth_email(payload.email.strip())
        linked_email = authenticated_email or submitted_email
        message_id = database.save_contact_message(
            utc_now(),
            payload.name.strip(),
            linked_email,
            payload.message.strip(),
            account_email=linked_email,
        )
        account_snapshot = sync_account_snapshot(linked_email)
        return {
            "status": "saved",
            "message_id": message_id,
            "email": linked_email,
            "account_email": linked_email,
            "account_file": (
                {
                    "file_name": account_snapshot["file_name"],
                    "path": account_snapshot["path"],
                    "updated_at": account_snapshot["updated_at"],
                }
                if account_snapshot else None
            ),
            "account_data": account_snapshot["data"] if account_snapshot else None,
            "database": database.get_database_status(account_email=linked_email),
        }

    @app.post("/api/evidence/import")
    async def api_import_evidence(
        request: Request,
        file: UploadFile | None = File(None),
        file_path: str | None = Form(None),
        source: str = Form("workbench_import"),
    ) -> dict[str, Any]:
        viewer_user = get_authenticated_user(request)
        account_email = viewer_user["email"] if viewer_user else None
        try:
            evidence_record, _ = await resolve_workbench_evidence(
                file,
                None,
                file_path,
                source,
                account_email=account_email,
                viewer_user=viewer_user,
            )
            account_snapshot = sync_account_snapshot(account_email)
            return {
                "status": "saved",
                "evidence": {
                    "id": evidence_record["id"],
                    "reference": evidence_record["reference"],
                    "name": evidence_record["original_name"],
                    "file_type": evidence_record["file_type"],
                    "mime_type": evidence_record["mime_type"],
                    "size": evidence_record["size"],
                    "hashes": evidence_record["hashes"],
                },
                "database": database.get_database_status(account_email=account_email),
                "account_file": (
                    {
                        "file_name": account_snapshot["file_name"],
                        "path": account_snapshot["path"],
                        "updated_at": account_snapshot["updated_at"],
                    }
                    if account_snapshot else None
                ),
            }
        except PermissionError as exc:
            raise HTTPException(status_code=403, detail=str(exc)) from exc
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except Exception as exc:
            raise HTTPException(status_code=500, detail=str(exc)) from exc

    @app.post("/api/analyze")
    def api_analyze(payload: AnalysisRequest, request: Request) -> dict[str, Any]:
        viewer_user = get_authenticated_user(request)
        account_email = viewer_user["email"] if viewer_user else None
        delivery_email = normalize_output_email(getattr(payload, "output_email", None), fallback_email=account_email)
        try:
            normalized_payload, evidence_file_id = prepare_request_payload(
                payload,
                source="analysis_request",
                account_email=account_email,
            )
            return execute_analysis(
                normalized_payload,
                evidence_file_id=evidence_file_id,
                account_email=account_email,
                delivery_email=delivery_email,
                viewer_user=viewer_user,
            )
        except PermissionError as exc:
            raise HTTPException(status_code=403, detail=str(exc)) from exc
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except Exception as exc:
            raise HTTPException(status_code=500, detail=str(exc)) from exc

    @app.post("/api/upload")
    async def api_upload_and_analyze(
        request: Request,
        file: UploadFile = File(...),
        analysis_type: str = Form("general"),
        output_email: str | None = Form(None),
    ) -> dict[str, Any]:
        viewer_user = get_authenticated_user(request)
        account_email = viewer_user["email"] if viewer_user else None
        delivery_email = normalize_output_email(output_email, fallback_email=account_email)
        try:
            content = await file.read()
            evidence_record = create_evidence_record_from_bytes(
                Path(file.filename or "uploaded_evidence.bin").name,
                content,
                "upload",
                file.content_type,
                account_email=account_email,
            )
            payload = AnalysisRequest(
                file_path=evidence_record["reference"],
                analysis_type=analysis_type,
                evidence_file_id=evidence_record["id"],
            )
            return execute_analysis(
                payload,
                evidence_file_id=evidence_record["id"],
                account_email=account_email,
                delivery_email=delivery_email,
                viewer_user=viewer_user,
            )
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except Exception as exc:
            raise HTTPException(status_code=500, detail=str(exc)) from exc
        finally:
            await file.close()

    @app.post("/api/metadata")
    async def api_metadata(
        request: Request,
        file: UploadFile | None = File(None),
        output_email: str | None = Form(None),
    ) -> dict[str, Any]:
        return await execute_uploaded_tool(
            file,
            tools_integration.extract_metadata,
            "exiftool",
            account_email=get_authenticated_account_email(request),
            delivery_email=normalize_output_email(output_email, fallback_email=get_authenticated_account_email(request)),
        )

    @app.post("/api/strings")
    async def api_strings(
        request: Request,
        file: UploadFile | None = File(None),
        output_email: str | None = Form(None),
    ) -> dict[str, Any]:
        return await execute_uploaded_tool(
            file,
            tools_integration.extract_strings,
            "strings",
            account_email=get_authenticated_account_email(request),
            delivery_email=normalize_output_email(output_email, fallback_email=get_authenticated_account_email(request)),
        )

    @app.post("/api/network")
    async def api_network(
        request: Request,
        file: UploadFile | None = File(None),
        output_email: str | None = Form(None),
    ) -> dict[str, Any]:
        return await execute_uploaded_tool(
            file,
            tools_integration.analyze_pcap,
            "tshark",
            account_email=get_authenticated_account_email(request),
            delivery_email=normalize_output_email(output_email, fallback_email=get_authenticated_account_email(request)),
        )

    @app.post("/api/hash")
    async def api_hash(
        request: Request,
        file: UploadFile | None = File(None),
        output_email: str | None = Form(None),
    ) -> dict[str, Any]:
        return await execute_uploaded_tool(
            file,
            tools_integration.generate_hash,
            "hashdeep",
            account_email=get_authenticated_account_email(request),
            delivery_email=normalize_output_email(output_email, fallback_email=get_authenticated_account_email(request)),
        )

    @app.post("/api/workbench/{tool_name}")
    async def api_workbench_run(
        request: Request,
        tool_name: str,
        file: UploadFile | None = File(None),
        evidence_file_id: int | None = Form(None),
        file_path: str | None = Form(None),
        output_email: str | None = Form(None),
    ) -> dict[str, Any]:
        canonical_tool_name = normalize_workbench_tool_name(tool_name)
        if not canonical_tool_name:
            raise HTTPException(status_code=404, detail=f"Unknown workbench '{tool_name}'")

        viewer_user = get_authenticated_user(request)
        account_email = viewer_user["email"] if viewer_user else None
        delivery_email = normalize_output_email(output_email, fallback_email=account_email)
        try:
            evidence_record, resolved_evidence_id = await resolve_workbench_evidence(
                file,
                evidence_file_id,
                file_path,
                source=f"workbench:{canonical_tool_name}",
                account_email=account_email,
                viewer_user=viewer_user,
            )
            return execute_workbench_tool(
                canonical_tool_name,
                evidence_record,
                resolved_evidence_id,
                account_email=account_email,
                delivery_email=delivery_email,
            )
        except PermissionError as exc:
            raise HTTPException(status_code=403, detail=str(exc)) from exc
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except Exception as exc:
            raise HTTPException(status_code=500, detail=str(exc)) from exc

    @app.post("/api/workspace/native-launch")
    def api_native_workspace_launch(payload: WorkspaceLaunchRequest, request: Request) -> dict[str, Any]:
        viewer_user = get_authenticated_user(request)
        account_email = viewer_user["email"] if viewer_user else None
        delivery_email = normalize_output_email(getattr(payload, "output_email", None), fallback_email=account_email)
        try:
            return execute_native_workspace_route(
                payload,
                account_email=account_email,
                delivery_email=delivery_email,
                viewer_user=viewer_user,
            )
        except PermissionError as exc:
            raise HTTPException(status_code=403, detail=str(exc)) from exc
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except Exception as exc:
            raise HTTPException(status_code=500, detail=str(exc)) from exc

    @app.post("/api/workspace/autopsy-launch")
    def api_autopsy_workspace_launch(payload: WorkspaceLaunchRequest, request: Request) -> dict[str, Any]:
        viewer_user = get_authenticated_user(request)
        account_email = viewer_user["email"] if viewer_user else None
        delivery_email = normalize_output_email(getattr(payload, "output_email", None), fallback_email=account_email)
        try:
            return execute_native_workspace_route(
                payload,
                workspace_kind="autopsy",
                account_email=account_email,
                delivery_email=delivery_email,
                viewer_user=viewer_user,
            )
        except PermissionError as exc:
            raise HTTPException(status_code=403, detail=str(exc)) from exc
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except Exception as exc:
            raise HTTPException(status_code=500, detail=str(exc)) from exc

    @app.post("/api/workspace/osforensics-launch")
    def api_osforensics_workspace_launch(payload: WorkspaceLaunchRequest, request: Request) -> dict[str, Any]:
        viewer_user = get_authenticated_user(request)
        account_email = viewer_user["email"] if viewer_user else None
        delivery_email = normalize_output_email(getattr(payload, "output_email", None), fallback_email=account_email)
        try:
            return execute_native_workspace_route(
                payload,
                workspace_kind="osforensics",
                account_email=account_email,
                delivery_email=delivery_email,
                viewer_user=viewer_user,
            )
        except PermissionError as exc:
            raise HTTPException(status_code=403, detail=str(exc)) from exc
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except Exception as exc:
            raise HTTPException(status_code=500, detail=str(exc)) from exc

    @app.post("/api/workspace/wireshark-launch")
    def api_wireshark_workspace_launch(payload: WorkspaceLaunchRequest, request: Request) -> dict[str, Any]:
        viewer_user = get_authenticated_user(request)
        account_email = viewer_user["email"] if viewer_user else None
        delivery_email = normalize_output_email(getattr(payload, "output_email", None), fallback_email=account_email)
        try:
            return execute_native_workspace_route(
                payload,
                workspace_kind="wireshark",
                account_email=account_email,
                delivery_email=delivery_email,
                viewer_user=viewer_user,
            )
        except PermissionError as exc:
            raise HTTPException(status_code=403, detail=str(exc)) from exc
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except Exception as exc:
            raise HTTPException(status_code=500, detail=str(exc)) from exc

    @app.post("/api/tools/autopsy/open")
    def api_autopsy_open(payload: AnalysisRequest, request: Request) -> dict[str, Any]:
        viewer_user = get_authenticated_user(request)
        account_email = viewer_user["email"] if viewer_user else None
        delivery_email = normalize_output_email(getattr(payload, "output_email", None), fallback_email=account_email)
        try:
            return execute_gui_tool_route(
                "autopsy",
                payload,
                account_email=account_email,
                delivery_email=delivery_email,
                viewer_user=viewer_user,
            )
        except PermissionError as exc:
            raise HTTPException(status_code=403, detail=str(exc)) from exc
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except Exception as exc:
            raise HTTPException(status_code=500, detail=str(exc)) from exc

    @app.post("/api/tools/osforensics/open")
    def api_osforensics_open(payload: AnalysisRequest, request: Request) -> dict[str, Any]:
        viewer_user = get_authenticated_user(request)
        account_email = viewer_user["email"] if viewer_user else None
        delivery_email = normalize_output_email(getattr(payload, "output_email", None), fallback_email=account_email)
        try:
            return execute_gui_tool_route(
                "osforensics",
                payload,
                account_email=account_email,
                delivery_email=delivery_email,
                viewer_user=viewer_user,
            )
        except PermissionError as exc:
            raise HTTPException(status_code=403, detail=str(exc)) from exc
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except Exception as exc:
            raise HTTPException(status_code=500, detail=str(exc)) from exc

    @app.post("/api/tools/ftk_imager/open")
    def api_ftk_imager_open(payload: AnalysisRequest, request: Request) -> dict[str, Any]:
        viewer_user = get_authenticated_user(request)
        account_email = viewer_user["email"] if viewer_user else None
        delivery_email = normalize_output_email(getattr(payload, "output_email", None), fallback_email=account_email)
        try:
            return execute_gui_tool_route(
                "ftk_imager",
                payload,
                account_email=account_email,
                delivery_email=delivery_email,
                viewer_user=viewer_user,
            )
        except PermissionError as exc:
            raise HTTPException(status_code=403, detail=str(exc)) from exc
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except Exception as exc:
            raise HTTPException(status_code=500, detail=str(exc)) from exc

    @app.post("/api/tools/wireshark/open")
    def api_wireshark_open(payload: AnalysisRequest, request: Request) -> dict[str, Any]:
        viewer_user = get_authenticated_user(request)
        account_email = viewer_user["email"] if viewer_user else None
        delivery_email = normalize_output_email(getattr(payload, "output_email", None), fallback_email=account_email)
        try:
            return execute_gui_tool_route(
                "wireshark",
                payload,
                account_email=account_email,
                delivery_email=delivery_email,
                viewer_user=viewer_user,
            )
        except PermissionError as exc:
            raise HTTPException(status_code=403, detail=str(exc)) from exc
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except Exception as exc:
            raise HTTPException(status_code=500, detail=str(exc)) from exc

    @app.post("/api/tools/exiftool/open")
    def api_exiftool_open(payload: AnalysisRequest, request: Request) -> dict[str, Any]:
        viewer_user = get_authenticated_user(request)
        account_email = viewer_user["email"] if viewer_user else None
        delivery_email = normalize_output_email(getattr(payload, "output_email", None), fallback_email=account_email)
        try:
            return execute_gui_tool_route(
                "exiftool",
                payload,
                account_email=account_email,
                delivery_email=delivery_email,
                viewer_user=viewer_user,
            )
        except PermissionError as exc:
            raise HTTPException(status_code=403, detail=str(exc)) from exc
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except Exception as exc:
            raise HTTPException(status_code=500, detail=str(exc)) from exc

    @app.post("/api/analyze-from-input")
    def api_analyze_from_input(request: Request) -> dict[str, Any]:
        viewer_user = get_authenticated_user(request)
        account_email = viewer_user["email"] if viewer_user else None
        try:
            payload = load_input(account_email=account_email)
            return execute_analysis(
                payload,
                evidence_file_id=getattr(payload, "evidence_file_id", None),
                account_email=account_email,
                delivery_email=account_email,
                viewer_user=viewer_user,
            )
        except PermissionError as exc:
            raise HTTPException(status_code=403, detail=str(exc)) from exc
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except Exception as exc:
            raise HTTPException(status_code=500, detail=str(exc)) from exc

    @app.post("/api/tools/disk/analyze")
    def api_disk_analyze(payload: AnalysisRequest, request: Request) -> dict[str, Any]:
        viewer_user = get_authenticated_user(request)
        account_email = viewer_user["email"] if viewer_user else None
        delivery_email = normalize_output_email(getattr(payload, "output_email", None), fallback_email=account_email)
        try:
            return execute_tool_route(
                "disk",
                payload,
                account_email=account_email,
                delivery_email=delivery_email,
                viewer_user=viewer_user,
            )
        except PermissionError as exc:
            raise HTTPException(status_code=403, detail=str(exc)) from exc
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except Exception as exc:
            raise HTTPException(status_code=500, detail=str(exc)) from exc

    @app.post("/api/tools/memory/analyze")
    def api_memory_analyze(payload: AnalysisRequest, request: Request) -> dict[str, Any]:
        viewer_user = get_authenticated_user(request)
        account_email = viewer_user["email"] if viewer_user else None
        delivery_email = normalize_output_email(getattr(payload, "output_email", None), fallback_email=account_email)
        try:
            return execute_tool_route(
                "memory",
                payload,
                account_email=account_email,
                delivery_email=delivery_email,
                viewer_user=viewer_user,
            )
        except PermissionError as exc:
            raise HTTPException(status_code=403, detail=str(exc)) from exc
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except Exception as exc:
            raise HTTPException(status_code=500, detail=str(exc)) from exc

    @app.post("/api/tools/network/analyze")
    def api_network_analyze(payload: AnalysisRequest, request: Request) -> dict[str, Any]:
        viewer_user = get_authenticated_user(request)
        account_email = viewer_user["email"] if viewer_user else None
        delivery_email = normalize_output_email(getattr(payload, "output_email", None), fallback_email=account_email)
        try:
            return execute_tool_route(
                "network",
                payload,
                account_email=account_email,
                delivery_email=delivery_email,
                viewer_user=viewer_user,
            )
        except PermissionError as exc:
            raise HTTPException(status_code=403, detail=str(exc)) from exc
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except Exception as exc:
            raise HTTPException(status_code=500, detail=str(exc)) from exc

    @app.post("/api/tools/log/analyze")
    def api_log_analyze(payload: AnalysisRequest, request: Request) -> dict[str, Any]:
        viewer_user = get_authenticated_user(request)
        account_email = viewer_user["email"] if viewer_user else None
        delivery_email = normalize_output_email(getattr(payload, "output_email", None), fallback_email=account_email)
        try:
            return execute_tool_route(
                "log",
                payload,
                account_email=account_email,
                delivery_email=delivery_email,
                viewer_user=viewer_user,
            )
        except PermissionError as exc:
            raise HTTPException(status_code=403, detail=str(exc)) from exc
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except Exception as exc:
            raise HTTPException(status_code=500, detail=str(exc)) from exc

    @app.post("/api/tools/general/analyze")
    def api_general_analyze(payload: AnalysisRequest, request: Request) -> dict[str, Any]:
        viewer_user = get_authenticated_user(request)
        account_email = viewer_user["email"] if viewer_user else None
        delivery_email = normalize_output_email(getattr(payload, "output_email", None), fallback_email=account_email)
        try:
            return execute_tool_route(
                "general",
                payload,
                account_email=account_email,
                delivery_email=delivery_email,
                viewer_user=viewer_user,
            )
        except PermissionError as exc:
            raise HTTPException(status_code=403, detail=str(exc)) from exc
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except Exception as exc:
            raise HTTPException(status_code=500, detail=str(exc)) from exc
else:
    app = None


def run_cli() -> int:
    print("=== Digital Forensics Platform ===")
    try:
        payload = load_input()
        result = execute_analysis(payload)
    except FileNotFoundError as exc:
        print(f"[-] {exc}")
        return 1
    except ValueError as exc:
        print(f"[-] {exc}")
        return 1
    except Exception as exc:
        print(f"[-] Analysis failed: {exc}")
        return 1

    print("[+] File Found!")
    print(f"[+] Detected File Type: {result['file']['type']}")
    print(f"[+] Internal Tool Status: {result['internal_analysis']['status']}")
    print(f"[+] External Tool Status: {result['tool_execution']['status']}")
    print(f"[+] Analysis saved in database with record ID {result['database']['analysis_record_id']}")
    if not FASTAPI_AVAILABLE:
        print("[!] FastAPI not available in this Python environment. Use the project venv to run server mode.")
    return 0


def run_server() -> int:
    if not FASTAPI_AVAILABLE or app is None:
        print("[-] FastAPI is not installed in this Python environment.")
        print("[!] Run server with: ..\\venv\\Scripts\\python main.py --serve")
        return 1

    import uvicorn

    host = os.environ.get("HOST", "0.0.0.0")
    try:
        port = int(os.environ.get("PORT", os.environ.get("DFP_PORT", "8000")))
    except ValueError:
        port = 8000

    uvicorn.run(app, host=host, port=port, reload=False)
    return 0


if __name__ == "__main__":
    if "--serve" in sys.argv:
        raise SystemExit(run_server())
    raise SystemExit(run_cli())
