from __future__ import annotations

import io
import logging
import os
import smtplib
import ssl
import zipfile
from email.message import EmailMessage
from typing import Any

import runtime_env

runtime_env.load_project_env()


LOGGER = logging.getLogger("digital_forensics_platform.output_email")
DEFAULT_SUBJECT = "Project Output Files"
EMAIL_PLACEHOLDER_VALUES = {
    "your-gmail-address@gmail.com",
    "your-gmail-app-password",
}


def normalize_email(value: str | None) -> str | None:
    normalized = (value or "").strip().lower()
    return normalized or None


def get_configuration_status() -> dict[str, Any]:
    runtime_env.load_project_env()
    raw_email_user = (os.environ.get("EMAIL_USER") or "").strip()
    raw_email_pass = (os.environ.get("EMAIL_PASS") or "").strip()
    normalized_user = normalize_email(raw_email_user)

    missing: list[str] = []
    if not normalized_user or raw_email_user in EMAIL_PLACEHOLDER_VALUES:
        missing.append("EMAIL_USER")
    if not raw_email_pass or raw_email_pass in EMAIL_PLACEHOLDER_VALUES:
        missing.append("EMAIL_PASS")

    return {
        "configured": len(missing) == 0,
        "sender_email": normalized_user,
        "missing": missing,
        "env_files": runtime_env.get_loaded_env_paths(),
    }


def is_configured() -> bool:
    return bool(get_configuration_status()["configured"])


def build_zip_attachment(
    attachments: list[dict[str, Any]],
    zip_name: str = "project-output-files.zip",
) -> dict[str, Any]:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, mode="w", compression=zipfile.ZIP_DEFLATED) as archive:
        for item in attachments:
            filename = str(item.get("filename") or "output.bin").replace("\\", "/").split("/")[-1]
            content = item.get("content", b"")
            if isinstance(content, str):
                content = content.encode("utf-8")
            archive.writestr(filename, content)

    return {
        "filename": zip_name,
        "content": buffer.getvalue(),
        "maintype": "application",
        "subtype": "zip",
    }


def send_email_with_attachments(
    recipient_email: str | None,
    body_text: str,
    attachments: list[dict[str, Any]],
    subject: str = DEFAULT_SUBJECT,
) -> dict[str, Any]:
    runtime_env.load_project_env()
    normalized_recipient = normalize_email(recipient_email)
    if not normalized_recipient:
        return {
            "status": "skipped",
            "message": "No recipient email was provided for output delivery",
        }

    email_config = get_configuration_status()
    email_user = os.environ.get("EMAIL_USER")
    email_pass = os.environ.get("EMAIL_PASS")
    if not email_config["configured"] or not email_user or not email_pass:
        LOGGER.warning("Email delivery skipped because EMAIL_USER or EMAIL_PASS is not configured")
        return {
            "status": "not_configured",
            "message": (
                "Set "
                + ", ".join(email_config["missing"] or ["EMAIL_USER", "EMAIL_PASS"])
                + " in your environment or project .env file to enable automatic email delivery"
            ),
            "recipient_email": normalized_recipient,
            "missing": email_config["missing"],
            "sender_email": email_config["sender_email"],
        }

    host = os.environ.get("EMAIL_HOST", "smtp.gmail.com")
    port = int(os.environ.get("EMAIL_PORT", "587"))
    use_ssl = os.environ.get("EMAIL_USE_SSL", "").strip().lower() in {"1", "true", "yes", "on"}

    message = EmailMessage()
    message["Subject"] = subject
    message["From"] = email_user
    message["To"] = normalized_recipient
    message.set_content(body_text)

    for attachment in attachments:
        content = attachment.get("content", b"")
        if isinstance(content, str):
            content = content.encode("utf-8")
        message.add_attachment(
            content,
            maintype=attachment.get("maintype", "application"),
            subtype=attachment.get("subtype", "octet-stream"),
            filename=attachment.get("filename", "attachment.bin"),
        )

    try:
        if use_ssl:
            with smtplib.SMTP_SSL(host, port, timeout=30, context=ssl.create_default_context()) as server:
                server.login(email_user, email_pass)
                server.send_message(message)
        else:
            with smtplib.SMTP(host, port, timeout=30) as server:
                server.ehlo()
                server.starttls(context=ssl.create_default_context())
                server.ehlo()
                server.login(email_user, email_pass)
                server.send_message(message)
        LOGGER.info("Sent project outputs email to %s with %s attachment(s)", normalized_recipient, len(attachments))
        return {
            "status": "sent",
            "message": "Project outputs emailed successfully",
            "recipient_email": normalized_recipient,
            "attachment_count": len(attachments),
        }
    except Exception as exc:
        LOGGER.exception("Email delivery failed for %s", normalized_recipient)
        return {
            "status": "error",
            "message": str(exc),
            "recipient_email": normalized_recipient,
            "attachment_count": len(attachments),
        }
