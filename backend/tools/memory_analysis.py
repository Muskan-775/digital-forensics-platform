from pathlib import Path


PRINTABLE_MIN = 32
PRINTABLE_MAX = 126


def analyze(file_path):
    try:
        path = Path(file_path)
        with path.open("rb") as source:
            sample = source.read(8192)

        printable_count = sum(1 for byte in sample if PRINTABLE_MIN <= byte <= PRINTABLE_MAX)
        return {
            "status": "completed",
            "message": "Memory sample inspected successfully",
            "file_name": path.name,
            "bytes_sampled": len(sample),
            "printable_ratio": round(printable_count / len(sample), 4) if sample else 0,
            "contains_pe_header": b"MZ" in sample,
        }
    except Exception as exc:
        return {
            "status": "error",
            "message": str(exc),
        }
