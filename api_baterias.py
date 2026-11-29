import json
from datetime import datetime, timezone
from pathlib import Path

from hid_reader import get_all_battery_status

STATUS_FILE_PATH = Path(__file__).resolve().parent / "battery_status.json"


def fetch_battery_payload(x11_timeout_sec: float = 2.0) -> dict:
    """Build a structured battery status payload from HID telemetry."""
    devices_list = get_all_battery_status(x11_timeout_sec=x11_timeout_sec)
    devices_map = {item["device_id"]: item for item in devices_list}

    return {
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "devices": devices_map,
        "items": devices_list,
    }


def save_battery_payload(payload: dict, output_path: Path = STATUS_FILE_PATH) -> Path:
    """Persist the battery status payload to a JSON file."""
    output_path.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    return output_path


def get_battery_snapshot(x11_timeout_sec: float = 2.0, persist: bool = True) -> dict:
    """Fetch current battery status and optionally save it to disk."""
    payload = fetch_battery_payload(x11_timeout_sec=x11_timeout_sec)
    if persist:
        save_battery_payload(payload)
    return payload


if __name__ == "__main__":
    snapshot = get_battery_snapshot(x11_timeout_sec=2.0, persist=True)
    print(json.dumps(snapshot, indent=2, ensure_ascii=False))