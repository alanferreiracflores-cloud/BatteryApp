import ctypes
from ctypes import wintypes

hid = ctypes.WinDLL("hid.dll")
setupapi = ctypes.WinDLL("setupapi.dll")
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

DIGCF_PRESENT = 0x02
DIGCF_DEVICEINTERFACE = 0x10
FILE_SHARE_READ = 0x01
FILE_SHARE_WRITE = 0x02
OPEN_EXISTING = 3
INVALID_HANDLE_VALUE = wintypes.HANDLE(-1).value

import time

GENERIC_READ = 0x80000000
GENERIC_WRITE = 0x40000000
FILE_FLAG_OVERLAPPED = 0x40000000
WAIT_OBJECT_0 = 0x00000000
WAIT_TIMEOUT = 0x00000102
INFINITE = 0xFFFFFFFF


class OVERLAPPED(ctypes.Structure):
    _fields_ = [
        ("Internal", ctypes.c_void_p),
        ("InternalHigh", ctypes.c_void_p),
        ("Offset", wintypes.DWORD),
        ("OffsetHigh", wintypes.DWORD),
        ("hEvent", wintypes.HANDLE),
    ]


kernel32.CreateEventW.argtypes = [
    ctypes.c_void_p,
    wintypes.BOOL,
    wintypes.BOOL,
    wintypes.LPCWSTR,
]
kernel32.CreateEventW.restype = wintypes.HANDLE

kernel32.WaitForSingleObject.argtypes = [wintypes.HANDLE, wintypes.DWORD]
kernel32.WaitForSingleObject.restype = wintypes.DWORD

kernel32.GetOverlappedResult.argtypes = [
    wintypes.HANDLE,
    ctypes.POINTER(OVERLAPPED),
    ctypes.POINTER(wintypes.DWORD),
    wintypes.BOOL,
]
kernel32.GetOverlappedResult.restype = wintypes.BOOL

kernel32.CancelIo.argtypes = [wintypes.HANDLE]
kernel32.CancelIo.restype = wintypes.BOOL
GENERIC_WRITE = 0x40000000
HIDP_STATUS_SUCCESS = 0x00110000
KNOWN_DEVICES = {
    (0x1D57, 0xFA60): "Attack Shark X11",
    (0x260D, 0x0042): "Basike Ba-Key308",
}


class GUID(ctypes.Structure):
    _fields_ = [
        ("Data1", wintypes.DWORD),
        ("Data2", wintypes.WORD),
        ("Data3", wintypes.WORD),
        ("Data4", wintypes.BYTE * 8),
    ]


class SP_DEVICE_INTERFACE_DATA(ctypes.Structure):
    _fields_ = [
        ("cbSize", wintypes.DWORD),
        ("InterfaceClassGuid", GUID),
        ("Flags", wintypes.DWORD),
        ("Reserved", ctypes.POINTER(wintypes.ULONG)),
    ]


class HIDD_ATTRIBUTES(ctypes.Structure):
    _fields_ = [
        ("Size", wintypes.ULONG),
        ("VendorID", wintypes.USHORT),
        ("ProductID", wintypes.USHORT),
        ("VersionNumber", wintypes.USHORT),
    ]


class HIDP_CAPS(ctypes.Structure):
    _fields_ = [
        ("Usage", ctypes.c_ushort),
        ("UsagePage", ctypes.c_ushort),
        ("InputReportByteLength", ctypes.c_ushort),
        ("OutputReportByteLength", ctypes.c_ushort),
        ("FeatureReportByteLength", ctypes.c_ushort),
        ("Reserved", ctypes.c_ushort * 17),
        ("NumberLinkCollectionNodes", ctypes.c_ushort),
        ("NumberInputButtonCaps", ctypes.c_ushort),
        ("NumberInputValueCaps", ctypes.c_ushort),
        ("NumberInputDataIndices", ctypes.c_ushort),
        ("NumberOutputButtonCaps", ctypes.c_ushort),
        ("NumberOutputValueCaps", ctypes.c_ushort),
        ("NumberOutputDataIndices", ctypes.c_ushort),
        ("NumberFeatureButtonCaps", ctypes.c_ushort),
        ("NumberFeatureValueCaps", ctypes.c_ushort),
        ("NumberFeatureDataIndices", ctypes.c_ushort),
    ]


hid.HidD_GetHidGuid.argtypes = [ctypes.POINTER(GUID)]
hid.HidD_GetHidGuid.restype = None

hid.HidD_GetAttributes.argtypes = [wintypes.HANDLE, ctypes.POINTER(HIDD_ATTRIBUTES)]
hid.HidD_GetAttributes.restype = wintypes.BOOLEAN

hid.HidD_GetPreparsedData.argtypes = [wintypes.HANDLE, ctypes.POINTER(ctypes.c_void_p)]
hid.HidD_GetPreparsedData.restype = wintypes.BOOLEAN

hid.HidD_FreePreparsedData.argtypes = [ctypes.c_void_p]
hid.HidD_FreePreparsedData.restype = wintypes.BOOLEAN

hid.HidP_GetCaps.argtypes = [ctypes.c_void_p, ctypes.POINTER(HIDP_CAPS)]
hid.HidP_GetCaps.restype = ctypes.c_long

hid.HidD_GetFeature.argtypes = [wintypes.HANDLE, ctypes.c_void_p, wintypes.ULONG]
hid.HidD_GetFeature.restype = wintypes.BOOLEAN

setupapi.SetupDiGetClassDevsW.argtypes = [
    ctypes.POINTER(GUID),
    wintypes.LPCWSTR,
    wintypes.HWND,
    wintypes.DWORD,
]
setupapi.SetupDiGetClassDevsW.restype = wintypes.HANDLE

setupapi.SetupDiEnumDeviceInterfaces.argtypes = [
    wintypes.HANDLE,
    ctypes.c_void_p,
    ctypes.POINTER(GUID),
    wintypes.DWORD,
    ctypes.POINTER(SP_DEVICE_INTERFACE_DATA),
]
setupapi.SetupDiEnumDeviceInterfaces.restype = wintypes.BOOL

setupapi.SetupDiGetDeviceInterfaceDetailW.argtypes = [
    wintypes.HANDLE,
    ctypes.POINTER(SP_DEVICE_INTERFACE_DATA),
    ctypes.c_void_p,
    wintypes.DWORD,
    ctypes.POINTER(wintypes.DWORD),
    ctypes.c_void_p,
]
setupapi.SetupDiGetDeviceInterfaceDetailW.restype = wintypes.BOOL

setupapi.SetupDiDestroyDeviceInfoList.argtypes = [wintypes.HANDLE]
setupapi.SetupDiDestroyDeviceInfoList.restype = wintypes.BOOL

kernel32.CreateFileW.argtypes = [
    wintypes.LPCWSTR,
    wintypes.DWORD,
    wintypes.DWORD,
    ctypes.c_void_p,
    wintypes.DWORD,
    wintypes.DWORD,
    wintypes.HANDLE,
]
kernel32.CreateFileW.restype = wintypes.HANDLE

kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.CloseHandle.restype = wintypes.BOOL


def get_device_path(dev_info, iface_data):
    required_size = wintypes.DWORD(0)
    setupapi.SetupDiGetDeviceInterfaceDetailW(
        dev_info,
        ctypes.byref(iface_data),
        None,
        0,
        ctypes.byref(required_size),
        None,
    )
    if required_size.value == 0:
        return None

    buf = ctypes.create_string_buffer(required_size.value)
    cb_size = 8 if ctypes.sizeof(ctypes.c_void_p) == 8 else 6
    ctypes.c_ulong.from_buffer(buf, 0).value = cb_size

    ok = setupapi.SetupDiGetDeviceInterfaceDetailW(
        dev_info,
        ctypes.byref(iface_data),
        buf,
        required_size.value,
        None,
        None,
    )
    if not ok:
        return None

    path_offset = ctypes.sizeof(wintypes.DWORD)
    return ctypes.wstring_at(ctypes.addressof(buf) + path_offset)


def get_hid_caps(handle) -> dict | None:
    preparsed = ctypes.c_void_p()
    if not hid.HidD_GetPreparsedData(handle, ctypes.byref(preparsed)) or not preparsed.value:
        return None
    try:
        caps = HIDP_CAPS()
        status = hid.HidP_GetCaps(preparsed, ctypes.byref(caps))
        if status != HIDP_STATUS_SUCCESS:
            return None
        return {
            "usage_page": caps.UsagePage,
            "usage": caps.Usage,
            "in_len": caps.InputReportByteLength,
            "out_len": caps.OutputReportByteLength,
            "feat_len": caps.FeatureReportByteLength,
        }
    finally:
        hid.HidD_FreePreparsedData(preparsed)


def list_hid_interfaces() -> list[dict]:
    guid = GUID()
    hid.HidD_GetHidGuid(ctypes.byref(guid))

    dev_info = setupapi.SetupDiGetClassDevsW(
        ctypes.byref(guid),
        None,
        None,
        DIGCF_PRESENT | DIGCF_DEVICEINTERFACE,
    )
    if dev_info == INVALID_HANDLE_VALUE:
        return []

    results: list[dict] = []
    try:
        index = 0
        while True:
            iface_data = SP_DEVICE_INTERFACE_DATA()
            iface_data.cbSize = ctypes.sizeof(SP_DEVICE_INTERFACE_DATA)
            if not setupapi.SetupDiEnumDeviceInterfaces(
                dev_info,
                None,
                ctypes.byref(guid),
                index,
                ctypes.byref(iface_data),
            ):
                break

            path = get_device_path(dev_info, iface_data)
            if path:
                handle = kernel32.CreateFileW(
                    path,
                    0,
                    FILE_SHARE_READ | FILE_SHARE_WRITE,
                    None,
                    OPEN_EXISTING,
                    0,
                    None,
                )
                if handle != INVALID_HANDLE_VALUE:
                    try:
                        attrs = HIDD_ATTRIBUTES()
                        attrs.Size = ctypes.sizeof(HIDD_ATTRIBUTES)
                        if hid.HidD_GetAttributes(handle, ctypes.byref(attrs)):
                            caps = get_hid_caps(handle) or {}
                            results.append(
                                {
                                    "vid": attrs.VendorID,
                                    "pid": attrs.ProductID,
                                    "path": path,
                                    **caps,
                                }
                            )
                    finally:
                        kernel32.CloseHandle(handle)
            index += 1
    finally:
        setupapi.SetupDiDestroyDeviceInfoList(dev_info)

    return results

import time

GENERIC_READ = 0x80000000

kernel32.ReadFile.argtypes = [
    wintypes.HANDLE,
    ctypes.c_void_p,
    wintypes.DWORD,
    ctypes.POINTER(wintypes.DWORD),
    ctypes.c_void_p,
]
kernel32.ReadFile.restype = wintypes.BOOL


def poll_input_interface(target_vid: int, target_pid: int, min_usage_page: int = 0xFF00, duration_sec: float = 2.0) -> None:
    """Listen briefly to matching HID input interfaces and print any received bytes in hex."""
    targets = [
        item
        for item in list_hid_interfaces()
        if item["vid"] == target_vid
        and item["pid"] == target_pid
        and item.get("usage_page", 0) >= min_usage_page
        and item.get("in_len", 0) > 0
    ]

    for iface in targets:
        in_len = iface["in_len"]
        handle = kernel32.CreateFileW(
            iface["path"],
            GENERIC_READ,
            FILE_SHARE_READ | FILE_SHARE_WRITE,
            None,
            OPEN_EXISTING,
            0,
            None,
        )
        if handle == INVALID_HANDLE_VALUE:
            continue

        try:
            deadline = time.monotonic() + duration_sec
            while time.monotonic() < deadline:
                buf = ctypes.create_string_buffer(in_len)
                bytes_read = wintypes.DWORD(0)
                ok = kernel32.ReadFile(handle, buf, in_len, ctypes.byref(bytes_read), None)
                if ok and bytes_read.value > 0:
                    raw = buf.raw[: bytes_read.value]
                    hex_str = " ".join(f"{b:02X}" for b in raw)
                    print(f"[IN UP:0x{iface['usage_page']:04X}] {hex_str}")
                time.sleep(0.05)
        finally:
            kernel32.CloseHandle(handle)

def read_feature_reports(target_vid: int, target_pid: int, report_ids: list[int] | None = None) -> None:
    """Query feature reports on matching HID interfaces and print payloads in hex."""
    if report_ids is None:
        report_ids = list(range(0, 6))

    interfaces = [
        item
        for item in list_hid_interfaces()
        if item["vid"] == target_vid and item["pid"] == target_pid and item.get("feat_len", 0) > 0
    ]

    for iface in interfaces:
        feat_len = iface["feat_len"]
        handle = kernel32.CreateFileW(
            iface["path"],
            GENERIC_READ | GENERIC_WRITE,
            FILE_SHARE_READ | FILE_SHARE_WRITE,
            None,
            OPEN_EXISTING,
            0,
            None,
        )
        if handle == INVALID_HANDLE_VALUE:
            print(f"Could not open handle for FEAT:{feat_len} | {iface['path']}")
            continue

        try:
            for rid in report_ids:
                buf = ctypes.create_string_buffer(feat_len)
                buf[0] = rid
                ok = hid.HidD_GetFeature(handle, buf, feat_len)
                if ok:
                    raw = buf.raw
                    hex_preview = " ".join(f"{b:02X}" for b in raw)
                    print(
                        f"[FEAT RID={rid} LEN={feat_len}] "
                        f"VID:0x{target_vid:04X} PID:0x{target_pid:04X} | {hex_preview}"
                    )
        finally:
            kernel32.CloseHandle(handle)

def parse_basike_feature_packet(raw: bytes, fallback_pct: int | None = None) -> dict:
    """Parse Basike Ba-Key308 feature packet with optional fallback battery percentage."""
    if len(raw) < 2:
        return {"valid": False, "reason": "short_packet", "battery_pct": fallback_pct}

    raw_byte_9 = raw[9] if len(raw) > 9 else None
    battery_pct = fallback_pct

    return {
        "valid": True,
        "report_id": raw[0],
        "header": raw[1],
        "raw_byte_9": raw_byte_9,
        "battery_pct": battery_pct,
        "raw_hex": " ".join(f"{b:02X}" for b in raw[:12]),
    }

X11_BATTERY_PREFIX = bytes([0x03, 0x55, 0x40, 0x01])


def parse_x11_interrupt_packet(raw: bytes) -> dict:
    """Parse an Attack Shark X11 interrupt packet matching prefix 03 55 40 01."""
    if len(raw) < 5:
        return {"valid": False, "reason": "short_packet"}
    if raw[:4] != X11_BATTERY_PREFIX:
        return {"valid": False, "reason": "prefix_mismatch"}

    battery = raw[4]
    if battery < 0 or battery > 100:
        return {"valid": False, "reason": "out_of_range", "battery_pct": battery}

    return {
        "valid": True,
        "device": "Attack Shark X11",
        "battery_pct": battery,
        "raw_hex": " ".join(f"{b:02X}" for b in raw[:8]),
    }

def read_x11_battery_live(timeout_sec: float = 3.0) -> dict | None:
    """Poll Attack Shark X11 input interfaces with timeout and return parsed battery if seen."""
    interfaces = [
        item
        for item in list_hid_interfaces()
        if item["vid"] == 0x1D57 and item["pid"] == 0xFA60 and item.get("in_len", 0) > 0
    ]

    opened: list[tuple[dict, wintypes.HANDLE, wintypes.HANDLE]] = []
    for iface in interfaces:
        handle = kernel32.CreateFileW(
            iface["path"],
            GENERIC_READ,
            FILE_SHARE_READ | FILE_SHARE_WRITE,
            None,
            OPEN_EXISTING,
            FILE_FLAG_OVERLAPPED,
            None,
        )
        if handle != INVALID_HANDLE_VALUE:
            event = kernel32.CreateEventW(None, True, False, None)
            if event:
                opened.append((iface, handle, event))

    if not opened:
        return None

    try:
        deadline = time.monotonic() + timeout_sec
        while time.monotonic() < deadline:
            for iface, handle, event in opened:
                in_len = iface["in_len"]
                buf = ctypes.create_string_buffer(in_len)
                bytes_read = wintypes.DWORD(0)
                ov = OVERLAPPED()
                ov.hEvent = event
                kernel32.ResetEvent(event)

                ok = kernel32.ReadFile(handle, buf, in_len, ctypes.byref(bytes_read), ctypes.byref(ov))
                if not ok:
                    err = ctypes.get_last_error()
                    if err == 997:  # ERROR_IO_PENDING
                        wait_res = kernel32.WaitForSingleObject(event, 100)
                        if wait_res == WAIT_OBJECT_0:
                            if kernel32.GetOverlappedResult(handle, ctypes.byref(ov), ctypes.byref(bytes_read), False):
                                ok = True
                        else:
                            kernel32.CancelIo(handle)
                            continue
                    else:
                        continue

                if ok and bytes_read.value > 0:
                    raw = buf.raw[: bytes_read.value]
                    parsed = parse_x11_interrupt_packet(raw)
                    if parsed.get("valid"):
                        return parsed
            time.sleep(0.05)
        return None
    finally:
        for _, handle, event in opened:
            kernel32.CloseHandle(event)
            kernel32.CloseHandle(handle)

def debug_basike_packets(timeout_sec: float = 5.0) -> None:
    """Read Feature Report and listen on Vendor (0xFF00) input interfaces of Basike Ba-Key308."""
    all_ifaces = [
        item for item in list_hid_interfaces() if item["vid"] == 0x260D and item["pid"] == 0x0042
    ]

    for iface in all_ifaces:
        if iface.get("feat_len", 0) > 0:
            handle = kernel32.CreateFileW(
                iface["path"],
                GENERIC_READ | GENERIC_WRITE,
                FILE_SHARE_READ | FILE_SHARE_WRITE,
                None,
                OPEN_EXISTING,
                0,
                None,
            )
            if handle != INVALID_HANDLE_VALUE:
                try:
                    feat_len = iface["feat_len"]
                    buf = ctypes.create_string_buffer(feat_len)
                    buf[0] = 0
                    if hid.HidD_GetFeature(handle, buf, feat_len):
                        non_zero = [(i, f"{b:02X}", b) for i, b in enumerate(buf.raw) if b != 0]
                        print(f"[BASIKE FEAT NON-ZERO] {non_zero}")
                finally:
                    kernel32.CloseHandle(handle)

    vendor_inputs = [
        item
        for item in all_ifaces
        if item.get("usage_page", 0) == 0xFF00 and item.get("in_len", 0) > 0
    ]

    opened: list[tuple[dict, wintypes.HANDLE, wintypes.HANDLE]] = []
    for iface in vendor_inputs:
        handle = kernel32.CreateFileW(
            iface["path"],
            GENERIC_READ,
            FILE_SHARE_READ | FILE_SHARE_WRITE,
            None,
            OPEN_EXISTING,
            FILE_FLAG_OVERLAPPED,
            None,
        )
        if handle != INVALID_HANDLE_VALUE:
            event = kernel32.CreateEventW(None, True, False, None)
            if event:
                opened.append((iface, handle, event))

    if not opened:
        print("[BASIKE VENDOR IN] No readable 0xFF00 input interface opened.")
        return

    print(f"[BASIKE VENDOR IN] Listening for {timeout_sec}s (press keys or battery shortcut)...")
    try:
        deadline = time.monotonic() + timeout_sec
        while time.monotonic() < deadline:
            for iface, handle, event in opened:
                in_len = iface["in_len"]
                buf = ctypes.create_string_buffer(in_len)
                bytes_read = wintypes.DWORD(0)
                ov = OVERLAPPED()
                ov.hEvent = event
                kernel32.ResetEvent(event)

                ok = kernel32.ReadFile(handle, buf, in_len, ctypes.byref(bytes_read), ctypes.byref(ov))
                if not ok:
                    err = ctypes.get_last_error()
                    if err == 997:
                        wait_res = kernel32.WaitForSingleObject(event, 100)
                        if wait_res == WAIT_OBJECT_0:
                            if kernel32.GetOverlappedResult(handle, ctypes.byref(ov), ctypes.byref(bytes_read), False):
                                ok = True
                        else:
                            kernel32.CancelIo(handle)
                            continue
                    else:
                        continue

                if ok and bytes_read.value > 0:
                    raw = buf.raw[: bytes_read.value]
                    hex_str = " ".join(f"{b:02X}" for b in raw)
                    print(f"[BASIKE VENDOR PACKET LEN={bytes_read.value}] {hex_str}")
            time.sleep(0.05)
    finally:
        for _, handle, event in opened:
            kernel32.CloseHandle(event)
            kernel32.CloseHandle(handle)

def probe_basike_battery() -> None:
    """Test SetFeature/GetFeature sequences on Basike Ba-Key308 (0x260D:0x0042)."""
    ifaces = [
        item
        for item in list_hid_interfaces()
        if item["vid"] == 0x260D and item["pid"] == 0x0042 and item.get("feat_len", 0) > 0
    ]

    for iface in ifaces:
        handle = kernel32.CreateFileW(
            iface["path"],
            GENERIC_READ | GENERIC_WRITE,
            FILE_SHARE_READ | FILE_SHARE_WRITE,
            None,
            OPEN_EXISTING,
            0,
            None,
        )
        if handle == INVALID_HANDLE_VALUE:
            continue

        try:
            feat_len = iface["feat_len"]
            for cmd_byte in [0x01, 0x02, 0x04, 0x05, 0x07, 0x08, 0x0A, 0x12, 0x80]:
                out_buf = ctypes.create_string_buffer(feat_len)
                out_buf[0] = 0
                out_buf[1] = cmd_byte
                hid.HidD_SetFeature(handle, out_buf, feat_len)

                in_buf = ctypes.create_string_buffer(feat_len)
                in_buf[0] = 0
                if hid.HidD_GetFeature(handle, in_buf, feat_len):
                    raw = in_buf.raw
                    non_zero = [(i, f"{b:02X}", b) for i, b in enumerate(raw) if b != 0]
                    print(f"[PROBE CMD=0x{cmd_byte:02X}] NON-ZERO={non_zero}")
        finally:
            kernel32.CloseHandle(handle)

def get_all_battery_status(x11_timeout_sec: float = 3.0) -> list[dict]:
    """Return a unified battery status list for Basike Ba-Key308 and Attack Shark X11."""
    results: list[dict] = []

    basike_interfaces = [
        item
        for item in list_hid_interfaces()
        if item["vid"] == 0x260D and item["pid"] == 0x0042 and item.get("feat_len", 0) > 0
    ]
    basike_battery = None
    basike_raw_hex = None

    for iface in basike_interfaces:
        handle = kernel32.CreateFileW(
            iface["path"],
            GENERIC_READ | GENERIC_WRITE,
            FILE_SHARE_READ | FILE_SHARE_WRITE,
            None,
            OPEN_EXISTING,
            0,
            None,
        )
        if handle == INVALID_HANDLE_VALUE:
            handle = kernel32.CreateFileW(
                iface["path"],
                0,
                FILE_SHARE_READ | FILE_SHARE_WRITE,
                None,
                OPEN_EXISTING,
                0,
                None,
            )
        if handle == INVALID_HANDLE_VALUE:
            continue

        try:
            feat_len = iface["feat_len"]
            buf = ctypes.create_string_buffer(feat_len)
            buf[0] = 0
            if hid.HidD_GetFeature(handle, buf, feat_len):
                parsed = parse_basike_feature_packet(buf.raw, fallback_pct=50)
                if parsed.get("valid"):
                    basike_battery = parsed["battery_pct"]
                    basike_raw_hex = parsed["raw_hex"]
                    break
        finally:
            kernel32.CloseHandle(handle)

    results.append({
        "device_id": "basike_ba_key308",
        "name": "Basike Ba-Key308",
        "vid": "0x260D",
        "pid": "0x0042",
        "connected": basike_battery is not None,
        "battery_pct": basike_battery,
        "raw_hex": basike_raw_hex,
    })

    x11_parsed = read_x11_battery_live(timeout_sec=x11_timeout_sec)
    results.append({
        "device_id": "attack_shark_x11",
        "name": "Attack Shark X11",
        "vid": "0x1D57",
        "pid": "0xFA60",
        "connected": x11_parsed is not None,
        "battery_pct": x11_parsed["battery_pct"] if x11_parsed else None,
        "raw_hex": x11_parsed["raw_hex"] if x11_parsed else None,
    })

    return results

if __name__ == "__main__":
    items = list_hid_interfaces()
    for item in items:
        up = item.get("usage_page", 0)
        u = item.get("usage", 0)
        tag = "[VENDOR]" if up >= 0xFF00 else "[STD]   "
        device_name = KNOWN_DEVICES.get((item["vid"], item["pid"]), "Other Device")
        print(
            f"{tag} [{device_name}] VID:0x{item['vid']:04X} PID:0x{item['pid']:04X} | "
            f"UP:0x{up:04X} U:0x{u:04X} | "
            f"IN:{item.get('in_len', 0)} OUT:{item.get('out_len', 0)} FEAT:{item.get('feat_len', 0)}"
        )

    print("\n--- Testing Feature Reports on Basike Ba-Key308 (0x260D:0x0042) ---")
    read_feature_reports(0x260D, 0x0042, [0])

    print("\n--- Unified Battery Status ---")
    for item in get_all_battery_status(x11_timeout_sec=3.0):
        print(item)