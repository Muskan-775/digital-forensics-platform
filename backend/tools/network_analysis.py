from pathlib import Path


PCAP_SIGNATURES = {
    "pcap_little_endian": b"\xd4\xc3\xb2\xa1",
    "pcap_big_endian": b"\xa1\xb2\xc3\xd4",
    "pcapng": b"\x0a\x0d\x0d\x0a",
}


def analyze(file_path):
    try:
        path = Path(file_path)
        with path.open("rb") as source:
            header = source.read(64)

        capture_format = "unknown"
        for name, signature in PCAP_SIGNATURES.items():
            if header.startswith(signature):
                capture_format = name
                break

        return {
            "status": "completed",
            "message": "Network capture inspected successfully",
            "file_name": path.name,
            "capture_format": capture_format,
            "bytes_sampled": len(header),
        }
    except Exception as exc:
        return {
            "status": "error",
            "message": str(exc),
        }
