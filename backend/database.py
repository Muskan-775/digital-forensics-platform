import json
import sqlite3
from contextlib import contextmanager
from typing import Any, Iterator

from storage_paths import DATABASE_PATH


@contextmanager
def get_connection() -> Iterator[sqlite3.Connection]:
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    try:
        yield connection
        connection.commit()
    finally:
        connection.close()


def _ensure_column(connection: sqlite3.Connection, table_name: str, column_name: str, definition: str) -> None:
    existing_columns = {
        row["name"]
        for row in connection.execute(f"PRAGMA table_info({table_name})").fetchall()
    }
    if column_name not in existing_columns:
        connection.execute(f"ALTER TABLE {table_name} ADD COLUMN {definition}")


def _serialize_json(value: Any) -> str:
    return json.dumps(value)


def _deserialize_json(value: str | None, fallback: Any) -> Any:
    if not value:
        return fallback
    try:
        return json.loads(value)
    except json.JSONDecodeError:
        return fallback


def _normalize_account_email(value: str | None) -> str | None:
    normalized = (value or "").strip().lower()
    return normalized or None


def _build_tool_summary(tool_name: str, status: str, raw_output: Any) -> str:
    if isinstance(raw_output, dict):
        message = raw_output.get("message")
        if message:
            return str(message)
        data = raw_output.get("data")
        if isinstance(data, dict):
            if "count" in data:
                return f"{tool_name} returned {data['count']} item(s)"
            if "summary" in data:
                return str(data["summary"])[:220]
            if "raw_output" in data:
                return str(data["raw_output"])[:220]
            if data:
                return f"{tool_name} completed with structured output"
        if raw_output:
            return f"{tool_name} finished with status {status}"
    return f"{tool_name} finished with status {status}"


def init_database() -> None:
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS tool_inventory (
                tool_name TEXT PRIMARY KEY,
                display_name TEXT NOT NULL,
                executable_path TEXT,
                available INTEGER NOT NULL DEFAULT 0,
                status TEXT NOT NULL,
                hint TEXT,
                last_checked_at TEXT NOT NULL
            )
            """
        )
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS evidence_files (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                original_name TEXT NOT NULL,
                file_type TEXT NOT NULL,
                mime_type TEXT NOT NULL,
                size INTEGER NOT NULL,
                md5 TEXT,
                sha256 TEXT,
                source TEXT NOT NULL,
                content_blob BLOB NOT NULL
            )
            """
        )
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS analysis_inputs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                saved_at TEXT NOT NULL,
                file_path TEXT NOT NULL,
                analysis_type TEXT NOT NULL
            )
            """
        )
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS analysis_runs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                requested_at TEXT NOT NULL,
                analysis_type TEXT NOT NULL,
                file_name TEXT NOT NULL,
                file_path TEXT NOT NULL,
                file_type TEXT NOT NULL,
                file_size INTEGER NOT NULL,
                md5 TEXT,
                sha256 TEXT,
                internal_status TEXT,
                external_status TEXT,
                suspicious_match_count INTEGER NOT NULL DEFAULT 0,
                summary_json TEXT NOT NULL,
                raw_result_json TEXT NOT NULL
            )
            """
        )
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS tool_runs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                executed_at TEXT NOT NULL,
                analysis_run_id INTEGER,
                evidence_file_id INTEGER,
                tool_name TEXT NOT NULL,
                execution_mode TEXT NOT NULL,
                status TEXT NOT NULL,
                summary TEXT,
                raw_output_json TEXT NOT NULL
            )
            """
        )
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS contact_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                submitted_at TEXT NOT NULL,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                message TEXT NOT NULL
            )
            """
        )
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS auth_users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                display_name TEXT,
                password_hash TEXT NOT NULL,
                password_salt TEXT NOT NULL,
                role TEXT NOT NULL DEFAULT 'user',
                is_owner INTEGER NOT NULL DEFAULT 0,
                is_active INTEGER NOT NULL DEFAULT 1,
                last_login_at TEXT
            )
            """
        )
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS web_assets (
                route_path TEXT PRIMARY KEY,
                source_path TEXT NOT NULL,
                content_type TEXT NOT NULL,
                checksum TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                content_blob BLOB NOT NULL
            )
            """
        )

        _ensure_column(connection, "evidence_files", "account_email", "account_email TEXT")
        _ensure_column(connection, "analysis_inputs", "evidence_file_id", "evidence_file_id INTEGER")
        _ensure_column(connection, "analysis_inputs", "account_email", "account_email TEXT")
        _ensure_column(connection, "analysis_runs", "evidence_file_id", "evidence_file_id INTEGER")
        _ensure_column(connection, "analysis_runs", "account_email", "account_email TEXT")
        _ensure_column(connection, "tool_runs", "account_email", "account_email TEXT")
        _ensure_column(connection, "contact_messages", "account_email", "account_email TEXT")


def upsert_tool_statuses(
    checked_at: str,
    tools: dict[str, dict[str, Any]],
) -> None:
    with get_connection() as connection:
        for tool_name, tool in tools.items():
            connection.execute(
                """
                INSERT INTO tool_inventory (
                    tool_name,
                    display_name,
                    executable_path,
                    available,
                    status,
                    hint,
                    last_checked_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(tool_name) DO UPDATE SET
                    display_name = excluded.display_name,
                    executable_path = excluded.executable_path,
                    available = excluded.available,
                    status = excluded.status,
                    hint = excluded.hint,
                    last_checked_at = excluded.last_checked_at
                """,
                (
                    tool_name,
                    tool.get("name", tool_name),
                    tool.get("path"),
                    1 if tool.get("available") else 0,
                    tool.get("status", "unknown"),
                    tool.get("hint"),
                    checked_at,
                ),
            )


def save_evidence_file(
    created_at: str,
    original_name: str,
    file_type: str,
    mime_type: str,
    size: int,
    md5: str | None,
    sha256: str | None,
    source: str,
    content_blob: bytes,
    account_email: str | None = None,
) -> int:
    init_database()
    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO evidence_files (
                created_at,
                original_name,
                file_type,
                mime_type,
                size,
                md5,
                sha256,
                source,
                content_blob,
                account_email
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                created_at,
                original_name,
                file_type,
                mime_type,
                size,
                md5,
                sha256,
                source,
                sqlite3.Binary(content_blob),
                _normalize_account_email(account_email),
            ),
        )
        return int(cursor.lastrowid)


def get_evidence_file(evidence_file_id: int) -> dict[str, Any] | None:
    init_database()
    with get_connection() as connection:
        row = connection.execute(
            """
            SELECT
                id,
                created_at,
                original_name,
                file_type,
                mime_type,
                size,
                md5,
                sha256,
                source,
                content_blob,
                account_email
            FROM evidence_files
            WHERE id = ?
            """,
            (evidence_file_id,),
        ).fetchone()

    if not row:
        return None

    return {
        "id": row["id"],
        "created_at": row["created_at"],
        "original_name": row["original_name"],
        "file_type": row["file_type"],
        "mime_type": row["mime_type"],
        "size": row["size"],
        "md5": row["md5"],
        "sha256": row["sha256"],
        "source": row["source"],
        "content_blob": bytes(row["content_blob"]),
        "account_email": row["account_email"],
    }


def list_recent_evidence_files(limit: int = 5, account_email: str | None = None) -> list[dict[str, Any]]:
    init_database()
    normalized_email = _normalize_account_email(account_email)
    with get_connection() as connection:
        if normalized_email:
            rows = connection.execute(
                """
                SELECT
                    id,
                    created_at,
                    original_name,
                    file_type,
                    mime_type,
                    size,
                    md5,
                    sha256,
                    source,
                    account_email
                FROM evidence_files
                WHERE lower(account_email) = lower(?)
                ORDER BY id DESC
                LIMIT ?
                """,
                (normalized_email, limit),
            ).fetchall()
        else:
            rows = connection.execute(
                """
                SELECT
                    id,
                    created_at,
                    original_name,
                    file_type,
                    mime_type,
                    size,
                    md5,
                    sha256,
                    source,
                    account_email
                FROM evidence_files
                ORDER BY id DESC
                LIMIT ?
                """,
                (limit,),
            ).fetchall()

    return [dict(row) for row in rows]


def save_analysis_input(
    saved_at: str,
    file_path: str,
    analysis_type: str,
    evidence_file_id: int | None = None,
    account_email: str | None = None,
) -> int:
    init_database()
    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO analysis_inputs (saved_at, file_path, analysis_type, evidence_file_id, account_email)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                saved_at,
                file_path,
                analysis_type,
                evidence_file_id,
                _normalize_account_email(account_email),
            ),
        )
        return int(cursor.lastrowid)


def save_analysis_run(
    result: dict[str, Any],
    evidence_file_id: int | None = None,
    account_email: str | None = None,
) -> int:
    init_database()
    file_info = result.get("file", {})
    hashes = file_info.get("hashes", {})
    content_scan = result.get("content_scan") or {}
    suspicious_count = len(content_scan.get("matches", []))

    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO analysis_runs (
                requested_at,
                analysis_type,
                file_name,
                file_path,
                file_type,
                file_size,
                md5,
                sha256,
                internal_status,
                external_status,
                suspicious_match_count,
                summary_json,
                raw_result_json,
                evidence_file_id,
                account_email
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                result.get("requested_at"),
                result.get("analysis_type"),
                file_info.get("name"),
                file_info.get("path"),
                file_info.get("type"),
                file_info.get("size", 0),
                hashes.get("md5"),
                hashes.get("sha256"),
                (result.get("internal_analysis") or {}).get("status"),
                (result.get("tool_execution") or {}).get("status"),
                suspicious_count,
                _serialize_json(result.get("summary", [])),
                _serialize_json(result),
                evidence_file_id,
                _normalize_account_email(account_email),
            ),
        )
        return int(cursor.lastrowid)


def save_tool_run(
    executed_at: str,
    tool_name: str,
    execution_mode: str,
    status: str,
    raw_output: Any,
    analysis_run_id: int | None = None,
    evidence_file_id: int | None = None,
    account_email: str | None = None,
) -> int:
    init_database()
    summary = _build_tool_summary(tool_name, status, raw_output)
    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO tool_runs (
                executed_at,
                analysis_run_id,
                evidence_file_id,
                tool_name,
                execution_mode,
                status,
                summary,
                raw_output_json,
                account_email
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                executed_at,
                analysis_run_id,
                evidence_file_id,
                tool_name,
                execution_mode,
                status,
                summary,
                _serialize_json(raw_output),
                _normalize_account_email(account_email),
            ),
        )
        return int(cursor.lastrowid)


def list_recent_tool_runs(limit: int = 8, account_email: str | None = None) -> list[dict[str, Any]]:
    init_database()
    normalized_email = _normalize_account_email(account_email)
    with get_connection() as connection:
        if normalized_email:
            rows = connection.execute(
                """
                SELECT
                    id,
                    executed_at,
                    analysis_run_id,
                    evidence_file_id,
                    tool_name,
                    execution_mode,
                    status,
                    summary,
                    raw_output_json,
                    account_email
                FROM tool_runs
                WHERE lower(account_email) = lower(?)
                ORDER BY id DESC
                LIMIT ?
                """,
                (normalized_email, limit),
            ).fetchall()
        else:
            rows = connection.execute(
                """
                SELECT
                    id,
                    executed_at,
                    analysis_run_id,
                    evidence_file_id,
                    tool_name,
                    execution_mode,
                    status,
                    summary,
                    raw_output_json,
                    account_email
                FROM tool_runs
                ORDER BY id DESC
                LIMIT ?
                """,
                (limit,),
            ).fetchall()

    recent_runs: list[dict[str, Any]] = []
    for row in rows:
        recent_runs.append(
            {
                "id": row["id"],
                "executed_at": row["executed_at"],
                "analysis_run_id": row["analysis_run_id"],
                "evidence_file_id": row["evidence_file_id"],
                "tool_name": row["tool_name"],
                "execution_mode": row["execution_mode"],
                "status": row["status"],
                "summary": row["summary"],
                "raw_output": _deserialize_json(row["raw_output_json"], {}),
                "account_email": row["account_email"],
            }
        )
    return recent_runs


def save_contact_message(
    submitted_at: str,
    name: str,
    email: str,
    message: str,
    account_email: str | None = None,
) -> int:
    init_database()
    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO contact_messages (submitted_at, name, email, message, account_email)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                submitted_at,
                name,
                email,
                message,
                _normalize_account_email(account_email),
            ),
        )
        return int(cursor.lastrowid)


def create_auth_user(
    created_at: str,
    email: str,
    password_hash: str,
    password_salt: str,
    display_name: str | None = None,
    role: str = "user",
    is_owner: bool = False,
    is_active: bool = True,
) -> int:
    init_database()
    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO auth_users (
                created_at,
                email,
                display_name,
                password_hash,
                password_salt,
                role,
                is_owner,
                is_active
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                created_at,
                email,
                display_name,
                password_hash,
                password_salt,
                role,
                1 if is_owner else 0,
                1 if is_active else 0,
            ),
        )
        return int(cursor.lastrowid)


def get_auth_user_by_email(email: str) -> dict[str, Any] | None:
    init_database()
    with get_connection() as connection:
        row = connection.execute(
            """
            SELECT
                id,
                created_at,
                email,
                display_name,
                password_hash,
                password_salt,
                role,
                is_owner,
                is_active,
                last_login_at
            FROM auth_users
            WHERE lower(email) = lower(?)
            LIMIT 1
            """,
            (email.strip(),),
        ).fetchone()

    if not row:
        return None

    return {
        "id": row["id"],
        "created_at": row["created_at"],
        "email": row["email"],
        "display_name": row["display_name"],
        "password_hash": row["password_hash"],
        "password_salt": row["password_salt"],
        "role": row["role"],
        "is_owner": bool(row["is_owner"]),
        "is_active": bool(row["is_active"]),
        "last_login_at": row["last_login_at"],
    }


def update_auth_user_last_login(email: str, last_login_at: str) -> None:
    init_database()
    with get_connection() as connection:
        connection.execute(
            """
            UPDATE auth_users
            SET last_login_at = ?
            WHERE lower(email) = lower(?)
            """,
            (last_login_at, email.strip()),
        )


def update_auth_user_password(email: str, password_hash: str, password_salt: str) -> None:
    init_database()
    with get_connection() as connection:
        connection.execute(
            """
            UPDATE auth_users
            SET password_hash = ?, password_salt = ?
            WHERE lower(email) = lower(?)
            """,
            (password_hash, password_salt, email.strip()),
        )


def save_web_asset(
    route_path: str,
    source_path: str,
    content_type: str,
    checksum: str,
    updated_at: str,
    content_blob: bytes,
) -> None:
    init_database()
    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO web_assets (
                route_path,
                source_path,
                content_type,
                checksum,
                updated_at,
                content_blob
            ) VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(route_path) DO UPDATE SET
                source_path = excluded.source_path,
                content_type = excluded.content_type,
                checksum = excluded.checksum,
                updated_at = excluded.updated_at,
                content_blob = excluded.content_blob
            """,
            (
                route_path,
                source_path,
                content_type,
                checksum,
                updated_at,
                sqlite3.Binary(content_blob),
            ),
        )


def get_web_asset(route_path: str) -> dict[str, Any] | None:
    init_database()
    with get_connection() as connection:
        row = connection.execute(
            """
            SELECT
                route_path,
                source_path,
                content_type,
                checksum,
                updated_at,
                content_blob
            FROM web_assets
            WHERE route_path = ?
            """,
            (route_path,),
        ).fetchone()

    if not row:
        return None

    return {
        "route_path": row["route_path"],
        "source_path": row["source_path"],
        "content_type": row["content_type"],
        "checksum": row["checksum"],
        "updated_at": row["updated_at"],
        "content_blob": bytes(row["content_blob"]),
    }


def list_web_assets(limit: int = 12) -> list[dict[str, Any]]:
    init_database()
    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT
                route_path,
                source_path,
                content_type,
                checksum,
                updated_at,
                LENGTH(content_blob) AS size
            FROM web_assets
            ORDER BY route_path
            LIMIT ?
            """,
            (limit,),
        ).fetchall()

    return [dict(row) for row in rows]


def list_recent_analysis_runs(limit: int = 8, account_email: str | None = None) -> list[dict[str, Any]]:
    init_database()
    normalized_email = _normalize_account_email(account_email)
    with get_connection() as connection:
        if normalized_email:
            rows = connection.execute(
                """
                SELECT
                    id,
                    requested_at,
                    analysis_type,
                    file_name,
                    file_path,
                    file_type,
                    file_size,
                    internal_status,
                    external_status,
                    suspicious_match_count,
                    summary_json,
                    evidence_file_id,
                    account_email
                FROM analysis_runs
                WHERE lower(account_email) = lower(?)
                ORDER BY id DESC
                LIMIT ?
                """,
                (normalized_email, limit),
            ).fetchall()
        else:
            rows = connection.execute(
                """
                SELECT
                    id,
                    requested_at,
                    analysis_type,
                    file_name,
                    file_path,
                    file_type,
                    file_size,
                    internal_status,
                    external_status,
                    suspicious_match_count,
                    summary_json,
                    evidence_file_id,
                    account_email
                FROM analysis_runs
                ORDER BY id DESC
                LIMIT ?
                """,
                (limit,),
            ).fetchall()

    history: list[dict[str, Any]] = []
    for row in rows:
        history.append(
            {
                "id": row["id"],
                "requested_at": row["requested_at"],
                "analysis_type": row["analysis_type"],
                "file_name": row["file_name"],
                "file_path": row["file_path"],
                "file_type": row["file_type"],
                "file_size": row["file_size"],
                "internal_status": row["internal_status"],
                "external_status": row["external_status"],
                "suspicious_match_count": row["suspicious_match_count"],
                "summary": _deserialize_json(row["summary_json"], []),
                "evidence_file_id": row["evidence_file_id"],
                "account_email": row["account_email"],
            }
        )
    return history


def list_tool_inventory() -> list[dict[str, Any]]:
    init_database()
    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT
                tool_name,
                display_name,
                executable_path,
                available,
                status,
                hint,
                last_checked_at
            FROM tool_inventory
            ORDER BY tool_name
            """
        ).fetchall()

    inventory: list[dict[str, Any]] = []
    for row in rows:
        inventory.append(
            {
                "tool_name": row["tool_name"],
                "display_name": row["display_name"],
                "executable_path": row["executable_path"],
                "available": bool(row["available"]),
                "status": row["status"],
                "hint": row["hint"],
                "last_checked_at": row["last_checked_at"],
            }
        )
    return inventory


def get_latest_analysis_input(account_email: str | None = None) -> dict[str, Any] | None:
    init_database()
    normalized_email = _normalize_account_email(account_email)
    with get_connection() as connection:
        if normalized_email:
            row = connection.execute(
                """
                SELECT id, saved_at, file_path, analysis_type, evidence_file_id, account_email
                FROM analysis_inputs
                WHERE lower(account_email) = lower(?)
                ORDER BY id DESC
                LIMIT 1
                """,
                (normalized_email,),
            ).fetchone()
        else:
            row = connection.execute(
                """
                SELECT id, saved_at, file_path, analysis_type, evidence_file_id, account_email
                FROM analysis_inputs
                ORDER BY id DESC
                LIMIT 1
                """
            ).fetchone()

    return dict(row) if row else None


def get_latest_analysis_result(account_email: str | None = None) -> dict[str, Any] | None:
    init_database()
    normalized_email = _normalize_account_email(account_email)
    with get_connection() as connection:
        if normalized_email:
            row = connection.execute(
                """
                SELECT raw_result_json
                FROM analysis_runs
                WHERE lower(account_email) = lower(?)
                ORDER BY id DESC
                LIMIT 1
                """,
                (normalized_email,),
            ).fetchone()
        else:
            row = connection.execute(
                """
                SELECT raw_result_json
                FROM analysis_runs
                ORDER BY id DESC
                LIMIT 1
                """
            ).fetchone()

    if not row:
        return None
    return _deserialize_json(row["raw_result_json"], None)


def list_recent_contact_messages(limit: int = 5, account_email: str | None = None) -> list[dict[str, Any]]:
    init_database()
    normalized_email = _normalize_account_email(account_email)
    with get_connection() as connection:
        if normalized_email:
            rows = connection.execute(
                """
                SELECT id, submitted_at, name, email, account_email, message
                FROM contact_messages
                WHERE lower(COALESCE(account_email, email)) = lower(?)
                ORDER BY id DESC
                LIMIT ?
                """,
                (normalized_email, limit),
            ).fetchall()
        else:
            rows = connection.execute(
                """
                SELECT id, submitted_at, name, email, account_email, message
                FROM contact_messages
                ORDER BY id DESC
                LIMIT ?
                """,
                (limit,),
            ).fetchall()

    return [dict(row) for row in rows]


def get_database_schema() -> list[dict[str, Any]]:
    init_database()
    with get_connection() as connection:
        tables = connection.execute(
            """
            SELECT name
            FROM sqlite_master
            WHERE type = 'table' AND name NOT LIKE 'sqlite_%'
            ORDER BY name
            """
        ).fetchall()

        schema: list[dict[str, Any]] = []
        for table in tables:
            table_name = table["name"]
            columns = connection.execute(
                f"PRAGMA table_info({table_name})"
            ).fetchall()
            schema.append(
                {
                    "table": table_name,
                    "columns": [
                        {
                            "name": column["name"],
                            "type": column["type"],
                            "not_null": bool(column["notnull"]),
                            "default": column["dflt_value"],
                            "primary_key": bool(column["pk"]),
                        }
                        for column in columns
                    ],
                }
            )
    return schema


def get_database_overview(account_email: str | None = None) -> dict[str, Any]:
    status = get_database_status(account_email=account_email)
    return {
        "status": status,
        "schema": get_database_schema(),
        "tool_inventory": list_tool_inventory(),
        "latest_input": get_latest_analysis_input(account_email=account_email),
        "latest_result": get_latest_analysis_result(account_email=account_email),
        "recent_analysis_runs": list_recent_analysis_runs(5, account_email=account_email),
        "recent_tool_runs": list_recent_tool_runs(8, account_email=account_email),
        "recent_evidence_files": list_recent_evidence_files(5, account_email=account_email),
        "web_assets": list_web_assets(12),
        "recent_contact_messages": list_recent_contact_messages(5, account_email=account_email),
    }


def get_database_status(account_email: str | None = None) -> dict[str, Any]:
    init_database()
    normalized_email = _normalize_account_email(account_email)
    with get_connection() as connection:
        if normalized_email:
            auth_user_count = connection.execute(
                "SELECT COUNT(*) FROM auth_users WHERE lower(email) = lower(?)",
                (normalized_email,),
            ).fetchone()[0]
        else:
            auth_user_count = connection.execute(
                "SELECT COUNT(*) FROM auth_users"
            ).fetchone()[0]
        tool_count = connection.execute(
            "SELECT COUNT(*) FROM tool_inventory"
        ).fetchone()[0]
        if normalized_email:
            input_count = connection.execute(
                "SELECT COUNT(*) FROM analysis_inputs WHERE lower(account_email) = lower(?)",
                (normalized_email,),
            ).fetchone()[0]
            analysis_count = connection.execute(
                "SELECT COUNT(*) FROM analysis_runs WHERE lower(account_email) = lower(?)",
                (normalized_email,),
            ).fetchone()[0]
            evidence_count = connection.execute(
                "SELECT COUNT(*) FROM evidence_files WHERE lower(account_email) = lower(?)",
                (normalized_email,),
            ).fetchone()[0]
            tool_run_count = connection.execute(
                "SELECT COUNT(*) FROM tool_runs WHERE lower(account_email) = lower(?)",
                (normalized_email,),
            ).fetchone()[0]
            contact_count = connection.execute(
                "SELECT COUNT(*) FROM contact_messages WHERE lower(COALESCE(account_email, email)) = lower(?)",
                (normalized_email,),
            ).fetchone()[0]
        else:
            input_count = connection.execute(
                "SELECT COUNT(*) FROM analysis_inputs"
            ).fetchone()[0]
            analysis_count = connection.execute(
                "SELECT COUNT(*) FROM analysis_runs"
            ).fetchone()[0]
            evidence_count = connection.execute(
                "SELECT COUNT(*) FROM evidence_files"
            ).fetchone()[0]
            tool_run_count = connection.execute(
                "SELECT COUNT(*) FROM tool_runs"
            ).fetchone()[0]
            contact_count = connection.execute(
                "SELECT COUNT(*) FROM contact_messages"
            ).fetchone()[0]
        web_asset_count = connection.execute(
            "SELECT COUNT(*) FROM web_assets"
        ).fetchone()[0]

    status = {
        "status": "connected",
        "engine": "sqlite",
        "path": str(DATABASE_PATH),
        "auth_users": auth_user_count,
        "tool_inventory": tool_count,
        "analysis_inputs": input_count,
        "analysis_runs": analysis_count,
        "evidence_files": evidence_count,
        "tool_runs": tool_run_count,
        "contact_messages": contact_count,
        "web_assets": web_asset_count,
    }
    if normalized_email:
        status["account_email"] = normalized_email
    return status


def get_account_activity(account_email: str, limit: int = 6) -> dict[str, Any]:
    normalized_email = _normalize_account_email(account_email)
    if not normalized_email:
        return {
            "account_email": None,
            "counts": get_database_status(account_email=None),
            "recent_analysis_runs": [],
            "recent_tool_runs": [],
            "recent_evidence_files": [],
            "recent_contact_messages": [],
        }

    status = get_database_status(account_email=normalized_email)
    return {
        "account_email": normalized_email,
        "counts": {
            "auth_users": status["auth_users"],
            "analysis_inputs": status["analysis_inputs"],
            "analysis_runs": status["analysis_runs"],
            "evidence_files": status["evidence_files"],
            "tool_runs": status["tool_runs"],
            "contact_messages": status["contact_messages"],
        },
        "recent_analysis_runs": list_recent_analysis_runs(limit, account_email=normalized_email),
        "recent_tool_runs": list_recent_tool_runs(limit, account_email=normalized_email),
        "recent_evidence_files": list_recent_evidence_files(limit, account_email=normalized_email),
        "recent_contact_messages": list_recent_contact_messages(limit, account_email=normalized_email),
    }
