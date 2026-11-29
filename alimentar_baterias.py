import json
import time
from datetime import datetime, timezone
from pathlib import Path

from api_baterias import STATUS_FILE_PATH, get_battery_snapshot, save_battery_payload

HISTORY_FILE_PATH = Path(__file__).resolve().parent / "battery_history.json"


def load_previous_status(status_path: Path = STATUS_FILE_PATH) -> dict:
    """Load the previously saved battery status JSON if it exists."""
    if not status_path.exists():
        return {}
    try:
        data = json.loads(status_path.read_text(encoding="utf-8"))
        return data.get("devices", {}) if isinstance(data, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}


def append_history_entry(payload: dict, history_path: Path = HISTORY_FILE_PATH, max_entries: int = 200) -> None:
    """Append a compact snapshot entry to battery_history.json."""
    entries: list[dict] = []
    if history_path.exists():
        try:
            loaded = json.loads(history_path.read_text(encoding="utf-8"))
            if isinstance(loaded, list):
                entries = loaded
        except (OSError, json.JSONDecodeError):
            entries = []

    compact_devices = {
        dev_id: {
            "connected": info.get("connected"),
            "battery_pct": info.get("battery_pct"),
        }
        for dev_id, info in payload.get("devices", {}).items()
    }
    entries.append({
        "timestamp": payload.get("updated_at", datetime.now(timezone.utc).isoformat()),
        "devices": compact_devices,
    })
    history_path.write_text(
        json.dumps(entries[-max_entries:], indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


def feed_battery_cycle(x11_timeout_sec: float = 2.0, keep_last_pct: bool = True) -> dict:
    """Run one battery poll cycle, preserve last known percentage if needed, and save outputs."""
    previous_devices = load_previous_status()
    payload = get_battery_snapshot(x11_timeout_sec=x11_timeout_sec, persist=False)

    for dev_id, info in payload.get("devices", {}).items():
        current_pct = info.get("battery_pct")
        prev_pct = previous_devices.get(dev_id, {}).get("battery_pct")
        if current_pct is None and keep_last_pct and prev_pct is not None:
            info["battery_pct"] = prev_pct
            info["cached_pct"] = True
        else:
            info["cached_pct"] = False

    payload["items"] = list(payload.get("devices", {}).values())
    save_battery_payload(payload, STATUS_FILE_PATH)
    append_history_entry(payload, HISTORY_FILE_PATH)
    return payload


def run_feed_loop(interval_sec: float = 30.0, x11_timeout_sec: float = 2.0) -> None:
    """Continuously feed battery telemetry every interval_sec seconds."""
    while True:
        snapshot = feed_battery_cycle(x11_timeout_sec=x11_timeout_sec, keep_last_pct=True)
        print(json.dumps(snapshot, indent=2, ensure_ascii=False))
        time.sleep(interval_sec)


if __name__ == "__main__":
    one_shot = feed_battery_cycle(x11_timeout_sec=2.0, keep_last_pct=True)
    print(json.dumps(one_shot, indent=2, ensure_ascii=False))