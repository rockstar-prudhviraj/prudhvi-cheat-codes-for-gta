"""
GTA Vice City - Cheat Code System (v1.1 & v1.0 Compatible)
Zero-injection external cheat launcher using Win32 SendInput hardware scan codes
and RegisterHotKey (Ctrl + Letter / Ctrl + Digit / Ctrl + Shift + Letter) for all 57 cheats.
"""

import ctypes
from ctypes import wintypes
import queue
import sys
import threading
import time
import tkinter as tk
from tkinter import ttk, messagebox

try:
    import winsound
except ImportError:
    winsound = None

MOD_CONTROL = 0x0002
MOD_SHIFT = 0x0004
MOD_NOREPEAT = 0x4000

# ---------------------------------------------------------------------------
# All 57 native GTA Vice City PC cheat codes verified inside gta-vc.exe
# Format: (code, effect, category, hotkey_label, hk_mods, hk_vk)
#   - 26 single-key Ctrl+Letter shortcuts (most popular cheats)
#   - 10 single-key Ctrl+Digit shortcuts (weapons, weather, world)
#   - 21 Ctrl+Shift+Letter shortcuts (skins & extra cheats)
# ---------------------------------------------------------------------------
CHEATS = [
    # Health & Armor
    ("ASPIRINE", "Full Health (also repairs current vehicle)", "Health & Armor", "Ctrl+H", MOD_CONTROL, ord("H")),
    ("PRECIOUSPROTECTION", "Full Armor", "Health & Armor", "Ctrl+A", MOD_CONTROL, ord("A")),
    ("ICANTTAKEITANYMORE", "Commit Suicide", "Health & Armor", "Ctrl+Shift+S", MOD_CONTROL | MOD_SHIFT, ord("S")),
    ("CERTAINDEATH", "Smoke a cigarette", "Health & Armor", "Ctrl+Shift+E", MOD_CONTROL | MOD_SHIFT, ord("E")),

    # Weapons
    ("THUGSTOOLS", "Weapon Set 1 (Light / Thug weapons)", "Weapons", "Ctrl+1", MOD_CONTROL, ord("1")),
    ("PROFESSIONALTOOLS", "Weapon Set 2 (Medium / Professional weapons)", "Weapons", "Ctrl+2", MOD_CONTROL, ord("2")),
    ("NUTTERTOOLS", "Weapon Set 3 (Heavy / Minigun, RPG, etc.)", "Weapons", "Ctrl+3", MOD_CONTROL, ord("3")),

    # Wanted & Law
    ("LEAVEMEALONE", "Clear / Lower Wanted Level", "Wanted & Law", "Ctrl+L", MOD_CONTROL, ord("L")),
    ("YOUWONTTAKEMEALIVE", "Raise Wanted Level (+2 stars)", "Wanted & Law", "Ctrl+U", MOD_CONTROL, ord("U")),
    ("CHASESTAT", "Show Media Attention Level (at 2+ stars)", "Wanted & Law", "Ctrl+Shift+C", MOD_CONTROL | MOD_SHIFT, ord("C")),

    # Vehicles (Spawning)
    ("PANZER", "Spawn Rhino Tank", "Vehicles", "Ctrl+T", MOD_CONTROL, ord("T")),
    ("GETTHEREFAST", "Spawn Sabre Turbo", "Vehicles", "Ctrl+S", MOD_CONTROL, ord("S")),
    ("GETTHEREVERYFASTINDEED", "Spawn Hotring Racer", "Vehicles", "Ctrl+R", MOD_CONTROL, ord("R")),
    ("GETTHEREAMAZINGLYFAST", "Spawn Hotring Racer #2", "Vehicles", "Ctrl+Q", MOD_CONTROL, ord("Q")),
    ("TRAVELINSTYLE", "Spawn Bloodring Banger", "Vehicles", "Ctrl+V", MOD_CONTROL, ord("V")),
    ("GETTHEREQUICKLY", "Spawn Bloodring Banger (alt)", "Vehicles", "Ctrl+Shift+G", MOD_CONTROL | MOD_SHIFT, ord("G")),
    ("THELASTRIDE", "Spawn Romero's Hearse", "Vehicles", "Ctrl+D", MOD_CONTROL, ord("D")),
    ("ROCKANDROLLCAR", "Spawn Love Fist Limo", "Vehicles", "Ctrl+C", MOD_CONTROL, ord("C")),
    ("RUBBISHCAR", "Spawn Trashmaster", "Vehicles", "Ctrl+J", MOD_CONTROL, ord("J")),
    ("BETTERTHANWALKING", "Spawn Caddy (Golf Cart)", "Vehicles", "Ctrl+K", MOD_CONTROL, ord("K")),

    # Vehicles (Modifiers)
    ("SEAWAYS", "Cars drive on water (toggle)", "Vehicles", "Ctrl+W", MOD_CONTROL, ord("W")),
    ("COMEFLYWITHME", "Cars fly / low gravity (toggle)", "Vehicles", "Ctrl+F", MOD_CONTROL, ord("F")),
    ("GRIPISEVERYTHING", "Perfect handling & car jump (horn) (toggle)", "Vehicles", "Ctrl+G", MOD_CONTROL, ord("G")),
    ("BIGBANG", "Blow up all nearby vehicles", "Vehicles", "Ctrl+B", MOD_CONTROL, ord("B")),
    ("WHEELSAREALLINEED", "Invisible cars / wheels only (toggle)", "Vehicles", "Ctrl+I", MOD_CONTROL, ord("I")),
    ("GREENLIGHT", "All traffic lights stay green", "Vehicles", "Ctrl+N", MOD_CONTROL, ord("N")),
    ("AHAIRDRESSERSCAR", "All traffic turns pink", "Vehicles", "Ctrl+P", MOD_CONTROL, ord("P")),
    ("IWANTITPAINTEDBLACK", "All traffic turns black", "Vehicles", "Ctrl+X", MOD_CONTROL, ord("X")),
    ("AIRSHIP", "Fast boats can fly (toggle)", "Vehicles", "Ctrl+Shift+A", MOD_CONTROL | MOD_SHIFT, ord("A")),
    ("LOADSOFLITTLETHINGS", "Bigger wheels on sports cars (toggle)", "Vehicles", "Ctrl+Shift+B", MOD_CONTROL | MOD_SHIFT, ord("B")),

    # Weather & Time
    ("APLEASANTDAY", "Sunny / clear weather", "Weather & Time", "Ctrl+E", MOD_CONTROL, ord("E")),
    ("ALOVELYDAY", "Very sunny weather", "Weather & Time", "Ctrl+4", MOD_CONTROL, ord("4")),
    ("ABITDRIEG", "Cloudy / overcast weather", "Weather & Time", "Ctrl+5", MOD_CONTROL, ord("5")),
    ("CATSANDDOGS", "Stormy / rainy weather", "Weather & Time", "Ctrl+O", MOD_CONTROL, ord("O")),
    ("CANTSEEATHING", "Foggy weather", "Weather & Time", "Ctrl+6", MOD_CONTROL, ord("6")),
    ("LIFEISPASSINGMEBY", "Speed up game clock", "Weather & Time", "Ctrl+7", MOD_CONTROL, ord("7")),
    ("ONSPEED", "Faster gameplay speed", "Weather & Time", "Ctrl+Y", MOD_CONTROL, ord("Y")),
    ("BOOOOOORING", "Slower gameplay speed", "Weather & Time", "Ctrl+Z", MOD_CONTROL, ord("Z")),

    # World & Traffic / Pedestrians
    ("FANNYMAGNET", "Women follow Tommy (toggle)", "World & Traffic", "Ctrl+M", MOD_CONTROL, ord("M")),
    ("FIGHTFIGHTFIGHT", "Pedestrian riot", "World & Traffic", "Ctrl+8", MOD_CONTROL, ord("8")),
    ("OURGODGIVENRIGHTTOBEARARMS", "Pedestrians carry weapons", "World & Traffic", "Ctrl+9", MOD_CONTROL, ord("9")),
    ("MIAMITRAFFIC", "Aggressive drivers", "World & Traffic", "Ctrl+Shift+M", MOD_CONTROL | MOD_SHIFT, ord("M")),
    ("NOBODYLIKESME", "Pedestrians attack Tommy", "World & Traffic", "Ctrl+Shift+N", MOD_CONTROL | MOD_SHIFT, ord("N")),
    ("CHICKSWITHGUNS", "Women carry weapons", "World & Traffic", "Ctrl+Shift+W", MOD_CONTROL | MOD_SHIFT, ord("W")),
    ("HOPINGIRL", "Nearby pedestrians hop in your car", "World & Traffic", "Ctrl+Shift+H", MOD_CONTROL | MOD_SHIFT, ord("H")),

    # Outfits & Skins
    ("STILLLIKEDRESSINGUP", "Change player skin randomly", "Outfits & Skins", "Ctrl+0", MOD_CONTROL, ord("0")),
    ("LOOKLIKELANCE", "Play as Lance Vance", "Outfits & Skins", "Ctrl+Shift+L", MOD_CONTROL | MOD_SHIFT, ord("L")),
    ("MYSONISALAWYER", "Play as Ken Rosenberg", "Outfits & Skins", "Ctrl+Shift+Y", MOD_CONTROL | MOD_SHIFT, ord("Y")),
    ("ILOOKLIKEHILARY", "Play as Hilary King", "Outfits & Skins", "Ctrl+Shift+K", MOD_CONTROL | MOD_SHIFT, ord("K")),
    ("ROCKANDROLLMAN", "Play as Jezz Torrent (Love Fist)", "Outfits & Skins", "Ctrl+Shift+J", MOD_CONTROL | MOD_SHIFT, ord("J")),
    ("ONEARMEDBANDIT", "Play as Phil Cassidy", "Outfits & Skins", "Ctrl+Shift+O", MOD_CONTROL | MOD_SHIFT, ord("O")),
    ("IDONTHAVETHEMONEYSONNY", "Play as Sonny Forelli", "Outfits & Skins", "Ctrl+Shift+I", MOD_CONTROL | MOD_SHIFT, ord("I")),
    ("FOXYLITTLETHING", "Play as Mercedes Cortez", "Outfits & Skins", "Ctrl+Shift+F", MOD_CONTROL | MOD_SHIFT, ord("F")),
    ("WELOVEOURDICK", "Play as Dick (Love Fist)", "Outfits & Skins", "Ctrl+Shift+V", MOD_CONTROL | MOD_SHIFT, ord("V")),
    ("CHEATSHAVEBEENCRACKED", "Play as Ricardo Diaz", "Outfits & Skins", "Ctrl+Shift+R", MOD_CONTROL | MOD_SHIFT, ord("R")),

    # Fun & Misc
    ("DEEPFRIEDMARSBARS", "Tommy becomes fat", "Fun & Misc", "Ctrl+Shift+D", MOD_CONTROL | MOD_SHIFT, ord("D")),
    ("PROGRAMMER", "Tommy gets skinny arms & legs", "Fun & Misc", "Ctrl+Shift+P", MOD_CONTROL | MOD_SHIFT, ord("P")),
]

# Build hotkey table: (id, label, mods, vk, code)
HOTKEYS = [
    (idx + 1, item[3], item[4], item[5], item[0])
    for idx, item in enumerate(CHEATS)
]

CATEGORIES = [
    "All",
    "Health & Armor",
    "Weapons",
    "Wanted & Law",
    "Vehicles",
    "Weather & Time",
    "World & Traffic",
    "Outfits & Skins",
    "Fun & Misc",
]

# ---------------------------------------------------------------------------
# Win32 API bindings for process detection, window focus, SendInput & HotKeys
# ---------------------------------------------------------------------------
user32 = ctypes.WinDLL("user32", use_last_error=True)
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

INPUT_KEYBOARD = 1
KEYEVENTF_KEYUP = 0x0002
KEYEVENTF_SCANCODE = 0x0008
MAPVK_VK_TO_VSC = 0
SW_RESTORE = 9
PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
WM_HOTKEY = 0x0312
WM_QUIT = 0x0012
VK_MENU = 0x12
VK_CONTROL = 0x11
VK_SHIFT = 0x10

ULONG_PTR = ctypes.c_size_t


class KEYBDINPUT(ctypes.Structure):
    _fields_ = [
        ("wVk", wintypes.WORD),
        ("wScan", wintypes.WORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR),
    ]


class MOUSEINPUT(ctypes.Structure):
    _fields_ = [
        ("dx", wintypes.LONG),
        ("dy", wintypes.LONG),
        ("mouseData", wintypes.DWORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR),
    ]


class HARDWAREINPUT(ctypes.Structure):
    _fields_ = [
        ("uMsg", wintypes.DWORD),
        ("wParamL", wintypes.WORD),
        ("wParamH", wintypes.WORD),
    ]


class _INPUT_UNION(ctypes.Union):
    _fields_ = [
        ("ki", KEYBDINPUT),
        ("mi", MOUSEINPUT),
        ("hi", HARDWAREINPUT),
    ]


class INPUT(ctypes.Structure):
    _fields_ = [
        ("type", wintypes.DWORD),
        ("u", _INPUT_UNION),
    ]


WNDENUMPROC = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

user32.EnumWindows.argtypes = [WNDENUMPROC, wintypes.LPARAM]
user32.EnumWindows.restype = wintypes.BOOL
user32.IsWindowVisible.argtypes = [wintypes.HWND]
user32.IsWindowVisible.restype = wintypes.BOOL
user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
user32.GetWindowThreadProcessId.restype = wintypes.DWORD
user32.GetWindowTextLengthW.argtypes = [wintypes.HWND]
user32.GetWindowTextLengthW.restype = ctypes.c_int
user32.GetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
user32.GetWindowTextW.restype = ctypes.c_int
user32.GetForegroundWindow.restype = wintypes.HWND
user32.SetForegroundWindow.argtypes = [wintypes.HWND]
user32.SetForegroundWindow.restype = wintypes.BOOL
user32.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
user32.ShowWindow.restype = wintypes.BOOL
user32.IsIconic.argtypes = [wintypes.HWND]
user32.IsIconic.restype = wintypes.BOOL
user32.AttachThreadInput.argtypes = [wintypes.DWORD, wintypes.DWORD, wintypes.BOOL]
user32.AttachThreadInput.restype = wintypes.BOOL
user32.MapVirtualKeyW.argtypes = [wintypes.UINT, wintypes.UINT]
user32.MapVirtualKeyW.restype = wintypes.UINT
user32.SendInput.argtypes = [wintypes.UINT, ctypes.POINTER(INPUT), ctypes.c_int]
user32.SendInput.restype = wintypes.UINT
user32.GetAsyncKeyState.argtypes = [ctypes.c_int]
user32.GetAsyncKeyState.restype = wintypes.SHORT
user32.RegisterHotKey.argtypes = [wintypes.HWND, ctypes.c_int, wintypes.UINT, wintypes.UINT]
user32.RegisterHotKey.restype = wintypes.BOOL
user32.UnregisterHotKey.argtypes = [wintypes.HWND, ctypes.c_int]
user32.UnregisterHotKey.restype = wintypes.BOOL
user32.GetMessageW.argtypes = [ctypes.POINTER(wintypes.MSG), wintypes.HWND, wintypes.UINT, wintypes.UINT]
user32.GetMessageW.restype = wintypes.BOOL
user32.PostThreadMessageW.argtypes = [wintypes.DWORD, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
user32.PostThreadMessageW.restype = wintypes.BOOL

kernel32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
kernel32.OpenProcess.restype = wintypes.HANDLE
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.CloseHandle.restype = wintypes.BOOL
kernel32.QueryFullProcessImageNameW.argtypes = [
    wintypes.HANDLE,
    wintypes.DWORD,
    wintypes.LPWSTR,
    ctypes.POINTER(wintypes.DWORD),
]
kernel32.QueryFullProcessImageNameW.restype = wintypes.BOOL
kernel32.GetCurrentThreadId.restype = wintypes.DWORD


def _get_process_name(pid: int) -> str:
    hproc = kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
    if not hproc:
        return ""
    try:
        buf = ctypes.create_unicode_buffer(512)
        size = wintypes.DWORD(len(buf))
        if kernel32.QueryFullProcessImageNameW(hproc, 0, buf, ctypes.byref(size)):
            return buf.value.rsplit("\\", 1)[-1].lower()
        return ""
    finally:
        kernel32.CloseHandle(hproc)


def find_vc_window():
    """Return (hwnd, title) for a running gta-vc.exe main window, or (None, '')."""
    matches = []

    def enum_cb(hwnd, _lparam):
        if not user32.IsWindowVisible(hwnd):
            return True
        pid = wintypes.DWORD(0)
        user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
        if pid.value == 0:
            return True
        pname = _get_process_name(pid.value)
        if pname == "gta-vc.exe":
            length = user32.GetWindowTextLengthW(hwnd)
            buf = ctypes.create_unicode_buffer(length + 1)
            user32.GetWindowTextW(hwnd, buf, length + 1)
            matches.append((hwnd, buf.value or "GTA: Vice City"))
            return False
        return True

    user32.EnumWindows(WNDENUMPROC(enum_cb), 0)
    if matches:
        return matches[0]
    return None, ""


def focus_window(hwnd) -> bool:
    if not hwnd:
        return False
    if user32.IsIconic(hwnd):
        user32.ShowWindow(hwnd, SW_RESTORE)
        time.sleep(0.15)
    fg = user32.GetForegroundWindow()
    if fg == hwnd:
        return True
    fg_tid = user32.GetWindowThreadProcessId(fg, None) if fg else 0
    cur_tid = kernel32.GetCurrentThreadId()
    attached = False
    try:
        if fg_tid and fg_tid != cur_tid:
            attached = bool(user32.AttachThreadInput(fg_tid, cur_tid, True))
        user32.SetForegroundWindow(hwnd)
    finally:
        if attached:
            user32.AttachThreadInput(fg_tid, cur_tid, False)
    return user32.GetForegroundWindow() == hwnd


def _send_scancode(vk: int, is_up: bool):
    scan = user32.MapVirtualKeyW(vk, MAPVK_VK_TO_VSC)
    flags = KEYEVENTF_SCANCODE | (KEYEVENTF_KEYUP if is_up else 0)
    inp = INPUT(
        type=INPUT_KEYBOARD,
        u=_INPUT_UNION(ki=KEYBDINPUT(wVk=0, wScan=scan, dwFlags=flags, time=0, dwExtraInfo=0)),
    )
    user32.SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))


def wait_modifiers_released(timeout_sec: float = 1.2):
    deadline = time.time() + timeout_sec
    while time.time() < deadline:
        alt = user32.GetAsyncKeyState(VK_MENU) & 0x8000
        ctrl = user32.GetAsyncKeyState(VK_CONTROL) & 0x8000
        shift = user32.GetAsyncKeyState(VK_SHIFT) & 0x8000
        if not (alt or ctrl or shift):
            return
        time.sleep(0.02)
    # Safety release if key stayed latched
    for vk in (VK_MENU, VK_SHIFT, VK_CONTROL):
        if user32.GetAsyncKeyState(vk) & 0x8000:
            _send_scancode(vk, True)
    time.sleep(0.03)


def send_cheat_string(code: str, focus_game: bool = True, hold_ms: int = 45, gap_ms: int = 45):
    """Send cheat letters as hardware scan codes (45ms hold/gap works cleanly at 30 FPS)."""
    hwnd, _ = find_vc_window()
    if not hwnd:
        return False, "gta-vc.exe is not running."

    wait_modifiers_released(1.2)

    if focus_game:
        focus_window(hwnd)
        time.sleep(0.22)

    hold_s = hold_ms / 1000.0
    gap_s = gap_ms / 1000.0

    for ch in code.upper():
        if "A" <= ch <= "Z" or "0" <= ch <= "9":
            vk = ord(ch)
            _send_scancode(vk, False)
            time.sleep(hold_s)
            _send_scancode(vk, True)
            time.sleep(gap_s)

    return True, f"Sent {code.upper()}"


# ---------------------------------------------------------------------------
# Background thread for Win32 RegisterHotKey (no low-level hooks)
# ---------------------------------------------------------------------------
class HotkeyManager:
    def __init__(self, on_hotkey):
        self.on_hotkey = on_hotkey
        self._thread = None
        self._thread_id = None
        self._ready = threading.Event()
        self.registered_count = 0
        self.failed_labels = []

    def start(self):
        if self._thread and self._thread.is_alive():
            return
        self._ready.clear()
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()
        self._ready.wait(timeout=2.0)

    def _run(self):
        self._thread_id = kernel32.GetCurrentThreadId()
        count = 0
        failed = []
        hk_map = {}
        for hk_id, label, mods, vk, code in HOTKEYS:
            if user32.RegisterHotKey(None, hk_id, mods | MOD_NOREPEAT, vk):
                count += 1
                hk_map[hk_id] = (code, label)
            else:
                failed.append(label)
        self.registered_count = count
        self.failed_labels = failed
        self._ready.set()

        msg = wintypes.MSG()
        while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
            if msg.message == WM_HOTKEY:
                hit = hk_map.get(msg.wParam)
                if hit:
                    self.on_hotkey(hit[0], hit[1])

        for hk_id in hk_map:
            user32.UnregisterHotKey(None, hk_id)
        self.registered_count = 0

    def stop(self):
        if self._thread_id:
            user32.PostThreadMessageW(self._thread_id, WM_QUIT, 0, 0)
        if self._thread and self._thread.is_alive():
            self._thread.join(timeout=1.0)
        self._thread = None
        self._thread_id = None


# ---------------------------------------------------------------------------
# GUI Application
# ---------------------------------------------------------------------------
class CheatSystemApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("GTA Vice City - Ctrl+Letter Cheat System (57/57 Cheats)")
        self.root.geometry("860x640")
        self.root.minsize(740, 520)
        self.root.configure(bg="#14111d")

        self.ui_queue = queue.Queue()
        self.send_lock = threading.Lock()
        self.hotkeys_enabled = tk.BooleanVar(value=True)
        self.sound_enabled = tk.BooleanVar(value=True)
        self.hk_manager = HotkeyManager(self._on_global_hotkey)

        self._build_style()
        self._build_ui()
        self._populate_list()

        self.hk_manager.start()
        self._update_hk_status()
        self._poll_status()
        self._process_queue()

        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

    def _build_style(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview",
                        background="#1d182b",
                        foreground="#f2eef9",
                        fieldbackground="#1d182b",
                        rowheight=26,
                        font=("Segoe UI", 9))
        style.configure("Treeview.Heading",
                        background="#2b2140",
                        foreground="#ff78c4",
                        font=("Segoe UI", 9, "bold"),
                        relief="flat")
        style.map("Treeview",
                  background=[("selected", "#ff3b9a")],
                  foreground=[("selected", "#ffffff")])
        style.configure("VC.TCombobox",
                        fieldbackground="#241d35",
                        background="#2b2140",
                        foreground="#f2eef9")

    def _build_ui(self):
        # Header
        header = tk.Frame(self.root, bg="#1f1630", pady=10, padx=14)
        header.pack(fill="x")

        title_frame = tk.Frame(header, bg="#1f1630")
        title_frame.pack(side="left", fill="x", expand=True)

        tk.Label(
            title_frame,
            text="VICE CITY CTRL+LETTER CHEAT SYSTEM",
            font=("Segoe UI", 14, "bold"),
            fg="#ff4fa8",
            bg="#1f1630",
        ).pack(anchor="w")
        tk.Label(
            title_frame,
            text="All 57 verified PC cheats mapped: Ctrl+A..Z  •  Ctrl+1..0  •  Ctrl+Shift+Letter  •  Works on v1.1 & v1.0",
            font=("Segoe UI", 8),
            fg="#b6a9cc",
            bg="#1f1630",
        ).pack(anchor="w")

        self.status_label = tk.Label(
            header,
            text="● Waiting for gta-vc.exe",
            font=("Segoe UI", 9, "bold"),
            fg="#f7b731",
            bg="#1f1630",
        )
        self.status_label.pack(side="right", padx=(8, 0))

        # Search & filter bar
        bar = tk.Frame(self.root, bg="#14111d", padx=14, pady=10)
        bar.pack(fill="x")

        tk.Label(bar, text="Search:", fg="#d8cee8", bg="#14111d", font=("Segoe UI", 9)).pack(side="left")
        self.search_var = tk.StringVar()
        self.search_var.trace_add("write", lambda *_: self._populate_list())
        search_entry = tk.Entry(
            bar,
            textvariable=self.search_var,
            bg="#241d35",
            fg="#ffffff",
            insertbackground="#ff4fa8",
            relief="flat",
            font=("Segoe UI", 10),
        )
        search_entry.pack(side="left", fill="x", expand=True, padx=(6, 10), ipady=4)

        tk.Label(bar, text="Category:", fg="#d8cee8", bg="#14111d", font=("Segoe UI", 9)).pack(side="left")
        self.cat_var = tk.StringVar(value="All")
        cat_box = ttk.Combobox(
            bar,
            textvariable=self.cat_var,
            values=CATEGORIES,
            state="readonly",
            width=16,
            style="VC.TCombobox",
        )
        cat_box.pack(side="left", padx=(6, 0))
        cat_box.bind("<<ComboboxSelected>>", lambda _e: self._populate_list())

        # Cheat table
        table_frame = tk.Frame(self.root, bg="#14111d", padx=14)
        table_frame.pack(fill="both", expand=True)

        cols = ("hotkey", "code", "effect", "category")
        self.tree = ttk.Treeview(table_frame, columns=cols, show="headings", selectmode="browse")
        self.tree.heading("hotkey", text="Hotkey")
        self.tree.heading("code", text="Cheat Code")
        self.tree.heading("effect", text="Effect")
        self.tree.heading("category", text="Category")
        self.tree.column("hotkey", width=100, anchor="center")
        self.tree.column("code", width=210, anchor="w")
        self.tree.column("effect", width=360, anchor="w")
        self.tree.column("category", width=125, anchor="w")

        vsb = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=vsb.set)
        self.tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")

        self.tree.bind("<Double-1>", lambda _e: self._activate_selected())
        self.tree.bind("<Return>", lambda _e: self._activate_selected())

        # Action bar
        actions = tk.Frame(self.root, bg="#14111d", padx=14, pady=10)
        actions.pack(fill="x")

        tk.Button(
            actions,
            text="Activate Selected Cheat",
            command=self._activate_selected,
            bg="#ff3b9a",
            fg="#ffffff",
            activebackground="#d92c80",
            activeforeground="#ffffff",
            relief="flat",
            font=("Segoe UI", 9, "bold"),
            padx=14,
            pady=6,
            cursor="hand2",
        ).pack(side="left")

        tk.Button(
            actions,
            text="Copy Code",
            command=self._copy_selected,
            bg="#2b2140",
            fg="#f2eef9",
            activebackground="#3c2f59",
            activeforeground="#ffffff",
            relief="flat",
            font=("Segoe UI", 9),
            padx=12,
            pady=6,
            cursor="hand2",
        ).pack(side="left", padx=(8, 0))

        self.custom_var = tk.StringVar()
        custom_entry = tk.Entry(
            actions,
            textvariable=self.custom_var,
            bg="#241d35",
            fg="#ffffff",
            insertbackground="#ff4fa8",
            relief="flat",
            font=("Consolas", 9),
            width=22,
        )
        custom_entry.pack(side="right", padx=(6, 0), ipady=5)
        custom_entry.bind("<Return>", lambda _e: self._activate_custom())
        tk.Button(
            actions,
            text="Send Custom",
            command=self._activate_custom,
            bg="#2dd4bf",
            fg="#0f172a",
            activebackground="#14b8a6",
            relief="flat",
            font=("Segoe UI", 9, "bold"),
            padx=10,
            pady=6,
            cursor="hand2",
        ).pack(side="right")

        # Hotkey footer
        footer = tk.Frame(self.root, bg="#1f1630", padx=14, pady=8)
        footer.pack(fill="x")

        tk.Checkbutton(
            footer,
            text="Enable All 57 In-Game Hotkeys",
            variable=self.hotkeys_enabled,
            command=self._toggle_hotkeys,
            fg="#ff78c4",
            bg="#1f1630",
            selectcolor="#2b2140",
            activebackground="#1f1630",
            activeforeground="#ff78c4",
            font=("Segoe UI", 8, "bold"),
        ).pack(side="left")

        tk.Checkbutton(
            footer,
            text="Beep on Activate",
            variable=self.sound_enabled,
            fg="#c7bddb",
            bg="#1f1630",
            selectcolor="#2b2140",
            activebackground="#1f1630",
            activeforeground="#ffffff",
            font=("Segoe UI", 8),
        ).pack(side="left", padx=(14, 0))

        tk.Label(
            footer,
            text="Quick: Ctrl+H Health • Ctrl+A Armor • Ctrl+L Clear Wanted • Ctrl+T Tank • Ctrl+W Water • Ctrl+F Fly • Ctrl+B Boom • Ctrl+1/2/3 Weapons",
            fg="#c7bddb",
            bg="#1f1630",
            font=("Segoe UI", 7),
        ).pack(side="right")

        self.msg_label = tk.Label(
            self.root,
            text="Ready. Press any Ctrl+Letter / Ctrl+Digit / Ctrl+Shift+Letter hotkey in-game.",
            fg="#9ae6b4",
            bg="#14111d",
            anchor="w",
            padx=14,
            pady=4,
            font=("Segoe UI", 8),
        )
        self.msg_label.pack(fill="x")

    def _populate_list(self):
        q = self.search_var.get().strip().lower()
        cat = self.cat_var.get()
        for row in self.tree.get_children():
            self.tree.delete(row)
        for code, effect, category, hk_label, _mods, _vk in CHEATS:
            if cat != "All" and category != cat:
                continue
            if q and (
                q not in code.lower()
                and q not in effect.lower()
                and q not in category.lower()
                and q not in hk_label.lower()
            ):
                continue
            self.tree.insert("", "end", values=(hk_label, code, effect, category))

    def _set_msg(self, text: str, color: str = "#9ae6b4"):
        self.msg_label.config(text=text, fg=color)

    def _beep(self, ok: bool):
        if not self.sound_enabled.get() or not winsound:
            return
        try:
            winsound.Beep(1040 if ok else 380, 45)
        except Exception:
            pass

    def _dispatch_cheat(self, code: str, focus_game: bool, label: str = ""):
        def worker():
            if not self.send_lock.acquire(blocking=False):
                return
            try:
                ok, msg = send_cheat_string(code, focus_game=focus_game)
                self._beep(ok)
                if label:
                    msg = f"[{label}] {msg}"
                self.ui_queue.put((ok, msg))
            finally:
                self.send_lock.release()

        threading.Thread(target=worker, daemon=True).start()

    def _activate_selected(self):
        sel = self.tree.selection()
        if not sel:
            self._set_msg("Select a cheat code from the list first.", "#f7b731")
            return
        code = self.tree.item(sel[0], "values")[1]
        self._set_msg(f"Sending {code} to gta-vc.exe...", "#7dd3fc")
        self._dispatch_cheat(code, focus_game=True)

    def _activate_custom(self):
        code = self.custom_var.get().strip().upper()
        code = "".join(ch for ch in code if ch.isalnum())
        if not code:
            self._set_msg("Type a cheat code (letters/digits) in the custom box.", "#f7b731")
            return
        self._set_msg(f"Sending custom code {code}...", "#7dd3fc")
        self._dispatch_cheat(code, focus_game=True)

    def _copy_selected(self):
        sel = self.tree.selection()
        if not sel:
            self._set_msg("Select a cheat code to copy.", "#f7b731")
            return
        code = self.tree.item(sel[0], "values")[1]
        self.root.clipboard_clear()
        self.root.clipboard_append(code)
        self._set_msg(f"Copied to clipboard: {code}", "#9ae6b4")

    def _on_global_hotkey(self, code: str, label: str):
        hwnd, _ = find_vc_window()
        if not hwnd:
            self._beep(False)
            self.ui_queue.put((False, f"[{label}] gta-vc.exe is not running."))
            return
        fg = user32.GetForegroundWindow()
        focus_needed = fg != hwnd
        self._dispatch_cheat(code, focus_game=focus_needed, label=label)

    def _toggle_hotkeys(self):
        if self.hotkeys_enabled.get():
            self.hk_manager.start()
        else:
            self.hk_manager.stop()
        self._update_hk_status()

    def _update_hk_status(self):
        if not self.hotkeys_enabled.get():
            self._set_msg("In-game hotkeys paused. Double-click cheats to activate.", "#f7b731")
        elif self.hk_manager.registered_count == len(HOTKEYS):
            self._set_msg(f"All {len(HOTKEYS)}/{len(HOTKEYS)} in-game Ctrl hotkeys active!", "#9ae6b4")
        else:
            skipped = ", ".join(self.hk_manager.failed_labels[:6])
            self._set_msg(
                f"{self.hk_manager.registered_count}/{len(HOTKEYS)} hotkeys active (in use by another app: {skipped}).",
                "#f7b731",
            )

    def _poll_status(self):
        hwnd, _ = find_vc_window()
        if hwnd:
            self.status_label.config(text="● Connected to gta-vc.exe", fg="#4ade80")
        else:
            self.status_label.config(text="● Waiting for gta-vc.exe", fg="#f7b731")
        self.root.after(1200, self._poll_status)

    def _process_queue(self):
        try:
            while True:
                ok, msg = self.ui_queue.get_nowait()
                self._set_msg(msg, "#9ae6b4" if ok else "#fca5a5")
        except queue.Empty:
            pass
        self.root.after(100, self._process_queue)

    def _on_close(self):
        self.hk_manager.stop()
        self.root.destroy()


def main():
    if sys.platform != "win32":
        messagebox.showerror("Unsupported OS", "This tool only runs on Windows.")
        return
    root = tk.Tk()
    CheatSystemApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
