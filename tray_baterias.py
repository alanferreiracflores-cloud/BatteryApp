import json
import sys
import threading
import time
from pathlib import Path

from PIL import Image, ImageDraw
import pystray

from alimentar_baterias import feed_battery_cycle
from api_baterias import STATUS_FILE_PATH


def get_asset_dir() -> Path:
    """Resolve asset folder both in development and inside a PyInstaller .exe bundle."""
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS)
    return Path(__file__).resolve().parent


ASSET_DIR = get_asset_dir()
MOUSE_ICON_PATH = ASSET_DIR / "Mouse.png"
KEYBOARD_ICON_PATH = ASSET_DIR / "teclado.png"


def create_fallback_icon(color: tuple[int, int, int] = (40, 160, 120)) -> Image.Image:
    """Create a simple fallback tray icon if a PNG file is missing."""
    img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.ellipse((8, 8, 56, 56), fill=color)
    return img


def load_tray_icon(icon_path: Path, fallback_color: tuple[int, int, int]) -> Image.Image:
    """Load a PNG icon from disk or fall back to a generated shape."""
    if icon_path.exists():
        try:
            return Image.open(icon_path).convert("RGBA")
        except OSError:
            pass
    return create_fallback_icon(fallback_color)


def read_current_status(status_path: Path = STATUS_FILE_PATH) -> dict:
    """Read battery_status.json safely."""
    if not status_path.exists():
        return {"devices": {}}
    try:
        data = json.loads(status_path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {"devices": {}}
    except (OSError, json.JSONDecodeError):
        return {"devices": {}}


def format_mouse_tooltip(status_data: dict) -> str:
    """Format tooltip for the Attack Shark X11 mouse icon."""
    mouse = status_data.get("devices", {}).get("attack_shark_x11", {})
    pct = mouse.get("battery_pct")
    return f"Attack Shark X11: {pct}%" if pct is not None else "Attack Shark X11: N/A"


def format_keyboard_tooltip(status_data: dict) -> str:
    """Format tooltip for the Basike Ba-Key308 keyboard icon."""
    kb = status_data.get("devices", {}).get("basike_ba_key308", {})
    pct = kb.get("battery_pct")
    return f"Basike Ba-Key308: {pct}%" if pct is not None else "Basike Ba-Key308: N/A"


def build_tray_app(refresh_interval_sec: float = 60.0) -> None:
    """Run dual system tray icons (mouse and keyboard) with toggle option."""
    initial_status = read_current_status()
    stop_event = threading.Event()
    show_keyboard_icon = {"visible": True}

    mouse_icon = pystray.Icon(
        "HubBattery_Mouse",
        load_tray_icon(MOUSE_ICON_PATH, (30, 144, 255)),
        format_mouse_tooltip(initial_status),
    )
    keyboard_icon = pystray.Icon(
        "HubBattery_Keyboard",
        load_tray_icon(KEYBOARD_ICON_PATH, (46, 204, 113)),
        format_keyboard_tooltip(initial_status),
    )

    def update_titles_and_menus() -> None:
        updated = read_current_status()
        mouse_icon.title = format_mouse_tooltip(updated)
        keyboard_icon.title = format_keyboard_tooltip(updated)
        mouse_icon.update_menu()
        keyboard_icon.update_menu()

    def refresh_now(tray_icon=None, item=None) -> None:
        feed_battery_cycle(x11_timeout_sec=2.0, keep_last_pct=True)
        update_titles_and_menus()

    def toggle_keyboard_icon(tray_icon=None, item=None) -> None:
        show_keyboard_icon["visible"] = not show_keyboard_icon["visible"]
        keyboard_icon.visible = show_keyboard_icon["visible"]
        update_titles_and_menus()

    def quit_app(tray_icon=None, item=None) -> None:
        stop_event.set()
        keyboard_icon.stop()
        mouse_icon.stop()

    def background_loop() -> None:
        while not stop_event.is_set():
            stop_event.wait(refresh_interval_sec)
            if stop_event.is_set():
                break
            try:
                refresh_now()
            except Exception:
                time.sleep(5)

    def create_shared_menu() -> pystray.Menu:
        status_data = read_current_status()
        devices = status_data.get("devices", {})
        kb = devices.get("basike_ba_key308", {})
        mouse = devices.get("attack_shark_x11", {})

        kb_label = f"Basike Ba-Key308: {kb.get('battery_pct', 'N/A')}%"
        mouse_label = f"Attack Shark X11: {mouse.get('battery_pct', 'N/A')}%"

        return pystray.Menu(
            pystray.MenuItem(kb_label, None, enabled=False),
            pystray.MenuItem(mouse_label, None, enabled=False),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem(
                "Exibir ícone do teclado",
                toggle_keyboard_icon,
                checked=lambda item: show_keyboard_icon["visible"],
            ),
            pystray.MenuItem("Atualizar agora", refresh_now),
            pystray.MenuItem("Sair", quit_app),
        )

    mouse_icon.menu = create_shared_menu()
    keyboard_icon.menu = create_shared_menu()

    def run_keyboard_tray() -> None:
        def on_kb_setup(tray_icon: pystray.Icon) -> None:
            tray_icon.visible = show_keyboard_icon["visible"]

        keyboard_icon.run(setup=on_kb_setup)

    def on_mouse_setup(tray_icon: pystray.Icon) -> None:
        tray_icon.visible = True
        threading.Thread(target=run_keyboard_tray, daemon=True).start()
        threading.Thread(target=background_loop, daemon=True).start()

    mouse_icon.run(setup=on_mouse_setup)


if __name__ == "__main__":
    build_tray_app(refresh_interval_sec=60.0)