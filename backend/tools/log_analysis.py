from pathlib import Path


KEYWORDS = ("error", "failed", "warning", "attack", "suspicious", "denied")


def analyze(file_path):
    try:
        path = Path(file_path)
        content = path.read_text(encoding="utf-8", errors="ignore")
        lowered = content.lower()
        matches = [keyword for keyword in KEYWORDS if keyword in lowered]

        return {
            "status": "completed",
            "message": "Log file inspected successfully",
            "file_name": path.name,
            "line_count": len(content.splitlines()),
            "keyword_hits": matches,
            "preview": content[:300],
        }
    except Exception as exc:
        return {
            "status": "error",
            "message": str(exc),
        }
