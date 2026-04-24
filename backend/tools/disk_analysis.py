from pathlib import Path


def analyze(file_path):
    try:
        path = Path(file_path)
        with path.open("rb") as source:
            header = source.read(4096)

        return {
            "status": "completed",
            "message": "Disk artifact inspected successfully",
            "file_name": path.name,
            "bytes_sampled": len(header),
            "starts_with_mz": header.startswith(b"MZ"),
            "non_zero_bytes": sum(1 for byte in header if byte != 0),
        }
    except Exception as exc:
        return {
            "status": "error",
            "message": str(exc),
        }
