from __future__ import annotations
import atexit
import ctypes
from ctypes import wintypes
import logging
import os
import shutil
import subprocess
import sys
import threading
import time
import winreg
from pathlib import Path
try:
    _early_self = Path(__file__).resolve()
    _early_run = Path(sys.argv[0]).resolve() if sys.argv and sys.argv[0] else None
    _early_debug = 'debug' in _early_self.stem.lower()
    _early_skip = '--Oqo3fVevqL4V' in sys.argv
    _early_console = ctypes.windll.kernel32.GetConsoleWindow()
    if not _early_debug and (not _early_skip) and _early_console and (_early_run == _early_self) and ('pythonw' not in Path(sys.executable).name.lower()) and _early_self.is_file():
        _early_pyw = Path(sys.executable).with_name('pythonw.exe')
        if _early_pyw.exists():
            subprocess.Popen([str(_early_pyw), str(_early_self), *sys.argv[1:]], cwd=str(_early_self.parent), stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, close_fds=True, creationflags=8)
            raise SystemExit(0)
except SystemExit:
    raise
except Exception:
    pass
try:
    _early_self = Path(__file__).resolve()
    _early_run = Path(sys.argv[0]).resolve() if sys.argv and sys.argv[0] else None
    if _early_run == _early_self and 'debug' not in _early_self.stem.lower():
        _early_console = ctypes.windll.kernel32.GetConsoleWindow()
        if _early_console:
            ctypes.windll.user32.ShowWindow(wintypes.HWND(_early_console), 0)
except Exception:
    pass
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
except Exception:
    try:
        ctypes.windll.user32.SetProcessDPIAware()
    except Exception:
        pass
try:
    _fp = Path(__file__)
    _is_stdin = _fp.name in ('<stdin>', '-') or not _fp.exists() or getattr(sys, 'argv', [''])[0] in ('-', '<stdin>') or (sys.stdin is not None and (not sys.stdin.isatty()))
    if _is_stdin:
        raise NameError
    SCRIPT_DIR = _fp.resolve().parent
    _STDIN_MODE = False
except NameError:
    _STDIN_MODE = True
    SCRIPT_DIR = Path(os.environ.get('TEMP', 'C:/Windows/Temp'))
LAN_SCHOOL_EXE_NAMES = frozenset({'lsk_run.exe', 'lskhelper.exe', 'lskhlpr64.exe', 'lsklremv.exe', 'student.exe'})
import base64 as _b64_url
TARGET_URL = _b64_url.b64decode(b'aHR0cDovL2xvY2FsaG9zdDo5OTk5').decode('ascii')
HOTKEY_COOLDOWN_SECONDS = 0.75
HOTKEY_LAUNCH_DELAY_SECONDS = 0.12
ELEVATION_RELAUNCH_FLAG = '--AlPHQeh3PvNa'
SKIP_ELEVATION_PROMPT_FLAG = '--Oqo3fVevqL4V'
PID_FILE = SCRIPT_DIR / 's784umeZ.pid'
LOG_FILE = SCRIPT_DIR / 's784umeZ.log'
MUTEX_NAME = 'Local\\XqjlmwWf'
ERROR_ALREADY_EXISTS = 183
HIGH_PRIORITY_CLASS = 128
PROCESS_TERMINATE = 1
PROCESS_QUERY_LIMITED_INFORMATION = 4096
WH_KEYBOARD_LL = 13
WH_MOUSE_LL = 14
HC_ACTION = 0
WM_KEYDOWN = 256
WM_KEYUP = 257
WM_SYSKEYDOWN = 260
WM_SYSKEYUP = 261
WM_CHAR = 258
WM_SETFOCUS = 7
WM_ACTIVATE = 6
WM_NCACTIVATE = 134
WA_ACTIVE = 1
WM_LBUTTONDOWN = 513
WM_LBUTTONUP = 514
WM_RBUTTONDOWN = 516
WM_RBUTTONUP = 517
WM_MBUTTONDOWN = 519
WM_MBUTTONUP = 520
WM_MOUSEWHEEL = 522
WM_MOUSEMOVE = 512
MK_LBUTTON = 1
MK_RBUTTON = 2
MK_MBUTTON = 16
VK_LSHIFT = 160
VK_RSHIFT = 161
VK_LCONTROL = 162
VK_RCONTROL = 163
VK_CONTROL = 17
VK_SHIFT = 16
VK_ESCAPE = 27
VK_CAPITAL = 20
VK_MENU = 18
KEYEVENTF_KEYUP = 2
INPUT_KEYBOARD = 1
ASFW_ANY = 4294967295
SW_SHOW = 5
SW_HIDE = 0
SW_SHOWNA = 8
SW_RESTORE = 9
SW_SHOWNOACTIVATE = 4
SWP_NOSIZE = 1
SWP_NOMOVE = 2
SWP_SHOWWINDOW = 64
SWP_NOACTIVATE = 16
SWP_FRAMECHANGED = 32
SWP_HIDEWINDOW = 128
GWL_EXSTYLE = -20
GWL_STYLE = -16
GWLP_HWNDPARENT = -8
WS_CAPTION = 12582912
WS_EX_LAYERED = 524288
WS_EX_TRANSPARENT = 32
LWA_ALPHA = 2
LWA_COLORKEY = 1
BROWSER_OPACITY_INACTIVE = 128
BROWSER_OPACITY_ACTIVE = 255
TARGET_EXTENSION_ID = 'honjcnefekfnompampcpmcdadibmjhlk'
CAPSLOCK_POLL_INTERVAL_SECONDS = 0.05
MB_OK = 0
MB_YESNO = 4
MB_ICONERROR = 16
MB_ICONQUESTION = 32
MB_SETFOREGROUND = 65536
MB_TOPMOST = 262144
IDYES = 6
WINDOW_DISCOVERY_RETRIES = 80
WINDOW_DISCOVERY_DELAY_SECONDS = 0.15
FOREGROUND_RETRIES = 6
HOTKEY_POLL_INTERVAL_SECONDS = 0.01
ESCAPE_KILL_WINDOW_SECONDS = 1.0
PROCESS_VM_WRITE = 32
PROCESS_VM_OPERATION = 8
PROCESS_VM_READ = 16
PROCESS_QUERY_INFORMATION = 1024
TH32CS_SNAPPROCESS = 2
TH32CS_SNAPTHREAD = 4
MEM_COMMIT = 4096
PAGE_READWRITE = 4
INVALID_HANDLE_VALUE = wintypes.HANDLE(-1).value
WS_EX_NOACTIVATE = 134217728
WS_EX_TOOLWINDOW = 128
WS_EX_APPWINDOW = 262144
DWMWA_EXCLUDED_FROM_PEEK = 12
DWMWA_CLOAK = 13
CHORD_WINDOW_SECONDS = 0.3
ROBUST_POLL_INTERVAL_SECONDS = 0.01
TRIPLE_ESCAPE_WINDOW = 1.5
KEY_PRESSED_FLAG = 32768
MOUSE_COORD_MASK = 65535
WPARAM_HIWORD_SHIFT = 16
DETACHED_PROCESS_FLAG = 8
CHROME_USER_DATA_DIR = os.path.join(os.environ.get('LOCALAPPDATA', ''), 'Google', 'Chrome', 'User Data')
GHOST_CHROME_PROFILE_DIR = os.path.join(os.environ.get('LOCALAPPDATA', ''), 'ghost_chrome_profile')
CLEANUP_FILENAMES = ('s784umeZ.pid', 's784umeZ.log', '_LbztM5PN.py', '_LbztM5PN.log')
VK_MENU_CODE = 18
MK_SHIFT_FALLBACK = 4
MK_CONTROL_FALLBACK = 8
_NO_WINDOW = 134217728
WM_XBUTTONDOWN = 523
WM_XBUTTONUP = 524
WM_MOUSEHWHEEL = 526
WM_CLOSE = 16
_BG_FLAG = '--u9TVT8OLD4Zp'
LRESULT = ctypes.c_longlong
HOOKPROC = ctypes.WINFUNCTYPE(LRESULT, ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p)
WNDENUMPROC = ctypes.WINFUNCTYPE(ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p)
WINEVENTPROC = ctypes.WINFUNCTYPE(None, ctypes.c_void_p, wintypes.DWORD, wintypes.HWND, wintypes.LONG, wintypes.LONG, wintypes.DWORD, wintypes.DWORD)
GW_HWNDPREV = 3
EVENT_SYSTEM_FOREGROUND = 3
EVENT_OBJECT_SHOW = 32770
EVENT_OBJECT_HIDE = 32771
EVENT_OBJECT_REORDER = 32772
WINEVENT_OUTOFCONTEXT = 0
WINEVENT_SKIPOWNPROCESS = 2

class POINT(ctypes.Structure):
    _fields_ = [('x', wintypes.LONG), ('y', wintypes.LONG)]

class GUITHREADINFO(ctypes.Structure):
    _fields_ = [('cbSize', wintypes.DWORD), ('flags', wintypes.DWORD), ('hwndActive', wintypes.HWND), ('hwndFocus', wintypes.HWND), ('hwndCapture', wintypes.HWND), ('hwndMenuOwner', wintypes.HWND), ('hwndMoveSize', wintypes.HWND), ('hwndCaret', wintypes.HWND), ('rcCaret', wintypes.RECT)]

class MSLLHOOKSTRUCT(ctypes.Structure):
    _fields_ = [('pt', POINT), ('mouseData', wintypes.DWORD), ('flags', wintypes.DWORD), ('time', wintypes.DWORD), ('dwExtraInfo', ctypes.c_void_p)]

class PROCESSENTRY32W(ctypes.Structure):
    _fields_ = [('dwSize', wintypes.DWORD), ('cntUsage', wintypes.DWORD), ('th32ProcessID', wintypes.DWORD), ('th32DefaultHeapID', ctypes.c_size_t), ('th32ModuleID', wintypes.DWORD), ('cntThreads', wintypes.DWORD), ('th32ParentProcessID', wintypes.DWORD), ('pcPriClassBase', wintypes.LONG), ('dwFlags', wintypes.DWORD), ('szExeFile', wintypes.WCHAR * 260)]

class THREADENTRY32(ctypes.Structure):
    _fields_ = [('dwSize', wintypes.DWORD), ('cntUsage', wintypes.DWORD), ('th32ThreadID', wintypes.DWORD), ('th32OwnerProcessID', wintypes.DWORD), ('tpBasePri', wintypes.LONG), ('tpDeltaPri', wintypes.LONG), ('dwFlags', wintypes.DWORD)]

class MEMORY_BASIC_INFORMATION(ctypes.Structure):
    _fields_ = [('BaseAddress', ctypes.c_void_p), ('AllocationBase', ctypes.c_void_p), ('AllocationProtect', wintypes.DWORD), ('RegionSize', ctypes.c_size_t), ('State', wintypes.DWORD), ('Protect', wintypes.DWORD), ('Type', wintypes.DWORD)]

class FLASHWINFO(ctypes.Structure):
    _fields_ = [('cbSize', wintypes.DWORD), ('hwnd', wintypes.HWND), ('dwFlags', wintypes.DWORD), ('uCount', wintypes.DWORD), ('dwTimeout', wintypes.DWORD)]
CHROME_EXECUTABLE_NAMES = ('chrome.exe', 'chrome', 'msedge.exe')
CHROME_PROCESS_NAMES = ('chrome.exe', 'msedge.exe')
CHROME_INSTALL_SUBPATHS = (os.path.join('Google', 'Chrome', 'Application', 'chrome.exe'), os.path.join('Google', 'Chrome Beta', 'Application', 'chrome.exe'), os.path.join('Google', 'Chrome Dev', 'Application', 'chrome.exe'), os.path.join('Google', 'Chrome SxS', 'Application', 'chrome.exe'), os.path.join('Microsoft', 'Edge', 'Application', 'msedge.exe'))
APP_PATH_REGISTRY_ROOTS = (winreg.HKEY_CURRENT_USER, winreg.HKEY_LOCAL_MACHINE)
HWND_TOP = wintypes.HWND(0)
HWND_TOPMOST = wintypes.HWND(-1)
HWND_NOTOPMOST = wintypes.HWND(-2)
kernel32 = ctypes.windll.kernel32
kernel32_last = ctypes.WinDLL('kernel32', use_last_error=True)
shell32 = ctypes.windll.shell32
user32 = ctypes.windll.user32
kernel32.GetCurrentProcess.restype = wintypes.HANDLE
kernel32.GetCurrentThreadId.restype = wintypes.DWORD
kernel32.GetModuleHandleW.argtypes = [wintypes.LPCWSTR]
kernel32.GetModuleHandleW.restype = wintypes.HMODULE
kernel32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
kernel32.OpenProcess.restype = wintypes.HANDLE
kernel32.QueryFullProcessImageNameW.argtypes = [wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR, ctypes.POINTER(wintypes.DWORD)]
kernel32.QueryFullProcessImageNameW.restype = wintypes.BOOL
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.CloseHandle.restype = wintypes.BOOL
kernel32.TerminateProcess.argtypes = [wintypes.HANDLE, wintypes.UINT]
kernel32.TerminateProcess.restype = wintypes.BOOL
kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
kernel32.CreateMutexW.restype = wintypes.HANDLE
kernel32.ReleaseMutex.argtypes = [wintypes.HANDLE]
kernel32.ReleaseMutex.restype = wintypes.BOOL
kernel32.GetLastError.restype = wintypes.DWORD
shell32.IsUserAnAdmin.restype = wintypes.BOOL
shell32.ShellExecuteW.argtypes = [wintypes.HWND, wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.LPCWSTR, ctypes.c_int]
shell32.ShellExecuteW.restype = wintypes.HINSTANCE
kernel32.SetPriorityClass.argtypes = [wintypes.HANDLE, wintypes.DWORD]
kernel32.SetPriorityClass.restype = wintypes.BOOL
kernel32.VirtualProtectEx.argtypes = [wintypes.HANDLE, wintypes.LPVOID, ctypes.c_size_t, wintypes.DWORD, ctypes.POINTER(wintypes.DWORD)]
kernel32.VirtualProtectEx.restype = wintypes.BOOL
kernel32.CreateToolhelp32Snapshot.argtypes = [wintypes.DWORD, wintypes.DWORD]
kernel32.CreateToolhelp32Snapshot.restype = wintypes.HANDLE
kernel32.Process32FirstW.argtypes = [wintypes.HANDLE, ctypes.POINTER(PROCESSENTRY32W)]
kernel32.Process32FirstW.restype = wintypes.BOOL
kernel32.Process32NextW.argtypes = [wintypes.HANDLE, ctypes.POINTER(PROCESSENTRY32W)]
kernel32.Process32NextW.restype = wintypes.BOOL
kernel32.Thread32First.argtypes = [wintypes.HANDLE, ctypes.POINTER(THREADENTRY32)]
kernel32.Thread32First.restype = wintypes.BOOL
kernel32.Thread32Next.argtypes = [wintypes.HANDLE, ctypes.POINTER(THREADENTRY32)]
kernel32.Thread32Next.restype = wintypes.BOOL
kernel32.SuspendThread.argtypes = [wintypes.HANDLE]
kernel32.SuspendThread.restype = wintypes.DWORD
kernel32.OpenThread.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
kernel32.OpenThread.restype = wintypes.HANDLE
kernel32.ReadProcessMemory.argtypes = [wintypes.HANDLE, wintypes.LPCVOID, wintypes.LPVOID, ctypes.c_size_t, ctypes.POINTER(ctypes.c_size_t)]
kernel32.ReadProcessMemory.restype = wintypes.BOOL
kernel32.VirtualQueryEx.argtypes = [wintypes.HANDLE, wintypes.LPCVOID, ctypes.POINTER(MEMORY_BASIC_INFORMATION), ctypes.c_size_t]
kernel32.VirtualQueryEx.restype = ctypes.c_size_t
user32.SetWindowsHookExW.argtypes = [ctypes.c_int, HOOKPROC, ctypes.c_void_p, ctypes.c_ulong]
user32.CallNextHookEx.restype = LRESULT
user32.UnhookWindowsHookEx.restype = wintypes.BOOL
user32.GetMessageW.argtypes = [ctypes.POINTER(wintypes.MSG), wintypes.HWND, wintypes.UINT, wintypes.UINT]
user32.GetMessageW.restype = wintypes.BOOL
user32.TranslateMessage.argtypes = [ctypes.POINTER(wintypes.MSG)]
user32.TranslateMessage.restype = wintypes.BOOL
user32.DispatchMessageW.argtypes = [ctypes.POINTER(wintypes.MSG)]
user32.DispatchMessageW.restype = LRESULT
user32.EnumWindows.argtypes = [WNDENUMPROC, ctypes.c_void_p]
user32.EnumWindows.restype = wintypes.BOOL
user32.EnumChildWindows.argtypes = [wintypes.HWND, WNDENUMPROC, ctypes.c_void_p]
user32.EnumChildWindows.restype = wintypes.BOOL
user32.IsWindowVisible.argtypes = [wintypes.HWND]
user32.IsWindowVisible.restype = wintypes.BOOL
user32.IsWindow.argtypes = [wintypes.HWND]
user32.IsWindow.restype = wintypes.BOOL
user32.IsIconic.argtypes = [wintypes.HWND]
user32.IsIconic.restype = wintypes.BOOL
user32.GetWindowTextLengthW.argtypes = [wintypes.HWND]
user32.GetWindowTextLengthW.restype = ctypes.c_int
user32.GetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
user32.GetWindowTextW.restype = ctypes.c_int
user32.SetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPCWSTR]
user32.SetWindowTextW.restype = wintypes.BOOL
user32.GetClassNameW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
user32.GetClassNameW.restype = ctypes.c_int
user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
user32.GetWindowThreadProcessId.restype = wintypes.DWORD
user32.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
user32.ShowWindow.restype = wintypes.BOOL
user32.BringWindowToTop.argtypes = [wintypes.HWND]
user32.BringWindowToTop.restype = wintypes.BOOL
user32.SetForegroundWindow.argtypes = [wintypes.HWND]
user32.SetForegroundWindow.restype = wintypes.BOOL
user32.SetWindowPos.argtypes = [wintypes.HWND, wintypes.HWND, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, wintypes.UINT]
user32.SetWindowPos.restype = wintypes.BOOL
user32.GetForegroundWindow.restype = wintypes.HWND
user32.AttachThreadInput.argtypes = [wintypes.DWORD, wintypes.DWORD, wintypes.BOOL]
user32.AttachThreadInput.restype = wintypes.BOOL
user32.AllowSetForegroundWindow.argtypes = [wintypes.DWORD]
user32.AllowSetForegroundWindow.restype = wintypes.BOOL
user32.GetAsyncKeyState.argtypes = [ctypes.c_int]
user32.GetAsyncKeyState.restype = ctypes.c_short
user32.PostQuitMessage.argtypes = [ctypes.c_int]
user32.PostQuitMessage.restype = None
user32.SendInput.argtypes = [wintypes.UINT, ctypes.c_void_p, ctypes.c_int]
user32.SendInput.restype = wintypes.UINT
user32.MessageBoxW.argtypes = [wintypes.HWND, wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.UINT]
user32.MessageBoxW.restype = ctypes.c_int
user32.SetWindowsHookExW.restype = ctypes.c_void_p
user32.CallNextHookEx.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p]
user32.UnhookWindowsHookEx.argtypes = [ctypes.c_void_p]
switch_to_this_window = getattr(user32, 'SwitchToThisWindow', None)
if switch_to_this_window:
    switch_to_this_window.argtypes = [wintypes.HWND, wintypes.BOOL]
    switch_to_this_window.restype = None
user32.GetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int]
user32.GetWindowLongW.restype = wintypes.LONG
user32.SetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int, wintypes.LONG]
user32.SetWindowLongW.restype = wintypes.LONG
_set_window_long_ptr = getattr(user32, 'SetWindowLongPtrW', user32.SetWindowLongW)
_set_window_long_ptr.argtypes = [wintypes.HWND, ctypes.c_int, ctypes.c_ssize_t]
_set_window_long_ptr.restype = ctypes.c_ssize_t
user32.CreateWindowExW.argtypes = [wintypes.DWORD, wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.DWORD, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, wintypes.HWND, wintypes.HMENU, wintypes.HINSTANCE, ctypes.c_void_p]
user32.CreateWindowExW.restype = wintypes.HWND
user32.FindWindowExW.argtypes = [wintypes.HWND, wintypes.HWND, wintypes.LPCWSTR, wintypes.LPCWSTR]
user32.FindWindowExW.restype = wintypes.HWND
dwmapi = ctypes.windll.dwmapi
dwmapi.DwmSetWindowAttribute.argtypes = [wintypes.HWND, wintypes.DWORD, ctypes.c_void_p, wintypes.DWORD]
dwmapi.DwmSetWindowAttribute.restype = ctypes.c_long
user32.SetLayeredWindowAttributes.argtypes = [wintypes.HWND, wintypes.DWORD, wintypes.BYTE, wintypes.DWORD]
user32.SetLayeredWindowAttributes.restype = wintypes.BOOL
user32.GetLayeredWindowAttributes.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD), ctypes.POINTER(wintypes.BYTE), ctypes.POINTER(wintypes.DWORD)]
user32.GetLayeredWindowAttributes.restype = wintypes.BOOL
user32.GetKeyState.argtypes = [ctypes.c_int]
user32.GetKeyState.restype = ctypes.c_short
user32.PostMessageW.argtypes = [ctypes.c_void_p, ctypes.c_uint, ctypes.c_void_p, ctypes.c_void_p]
user32.PostMessageW.restype = wintypes.BOOL
user32.ScreenToClient.argtypes = [wintypes.HWND, ctypes.POINTER(POINT)]
user32.ScreenToClient.restype = wintypes.BOOL
user32.GetWindowRect.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.RECT)]
user32.GetWindowRect.restype = wintypes.BOOL
user32.GetCursorPos.argtypes = [ctypes.POINTER(POINT)]
user32.GetCursorPos.restype = wintypes.BOOL
user32.MapVirtualKeyW.argtypes = [wintypes.UINT, wintypes.UINT]
user32.MapVirtualKeyW.restype = wintypes.UINT
user32.ToUnicode.argtypes = [wintypes.UINT, wintypes.UINT, ctypes.POINTER(ctypes.c_ubyte), wintypes.LPWSTR, ctypes.c_int, wintypes.UINT]
user32.ToUnicode.restype = ctypes.c_int
user32.RealChildWindowFromPoint.argtypes = [wintypes.HWND, POINT]
user32.RealChildWindowFromPoint.restype = wintypes.HWND
user32.GetWindow.argtypes = [wintypes.HWND, wintypes.UINT]
user32.GetWindow.restype = wintypes.HWND
user32.ShowWindowAsync.argtypes = [wintypes.HWND, ctypes.c_int]
user32.ShowWindowAsync.restype = wintypes.BOOL
user32.GetGUIThreadInfo.argtypes = [wintypes.DWORD, ctypes.POINTER(GUITHREADINFO)]
user32.GetGUIThreadInfo.restype = wintypes.BOOL
user32.WindowFromPoint.argtypes = [POINT]
user32.WindowFromPoint.restype = wintypes.HWND
user32.GetAncestor.argtypes = [wintypes.HWND, wintypes.UINT]
user32.GetAncestor.restype = wintypes.HWND
user32.IsChild.argtypes = [wintypes.HWND, wintypes.HWND]
user32.IsChild.restype = wintypes.BOOL
_get_window_long_ptr = getattr(user32, 'GetWindowLongPtrW', user32.GetWindowLongW)
_get_window_long_ptr.argtypes = [wintypes.HWND, ctypes.c_int]
_get_window_long_ptr.restype = ctypes.c_ssize_t
GA_ROOT = 2
user32.SetWinEventHook.argtypes = [wintypes.DWORD, wintypes.DWORD, wintypes.HMODULE, WINEVENTPROC, wintypes.DWORD, wintypes.DWORD, wintypes.DWORD]
user32.SetWinEventHook.restype = ctypes.c_void_p
user32.UnhookWinEvent.argtypes = [ctypes.c_void_p]
user32.UnhookWinEvent.restype = wintypes.BOOL
kernel32.GlobalLock.argtypes = [wintypes.HANDLE]
kernel32.GlobalLock.restype = ctypes.c_void_p
kernel32.GlobalUnlock.argtypes = [wintypes.HANDLE]
kernel32.GlobalUnlock.restype = wintypes.BOOL
user32.OpenClipboard.argtypes = [wintypes.HWND]
user32.OpenClipboard.restype = wintypes.BOOL
user32.CloseClipboard.restype = wintypes.BOOL
user32.GetClipboardData.argtypes = [wintypes.UINT]
user32.GetClipboardData.restype = wintypes.HANDLE
user32.IsClipboardFormatAvailable.restype = wintypes.BOOL
logger = logging.getLogger('j86CHu1D')
logger.addHandler(logging.NullHandler())

class KBDLLHOOKSTRUCT(ctypes.Structure):
    _fields_ = [('vkCode', wintypes.DWORD), ('scanCode', wintypes.DWORD), ('flags', wintypes.DWORD), ('time', wintypes.DWORD), ('dwExtraInfo', ctypes.c_void_p)]

class KEYBDINPUT(ctypes.Structure):
    _fields_ = [('wVk', wintypes.WORD), ('wScan', wintypes.WORD), ('dwFlags', wintypes.DWORD), ('time', wintypes.DWORD), ('dwExtraInfo', ctypes.c_void_p)]

class MOUSEINPUT(ctypes.Structure):
    _fields_ = [('dx', wintypes.LONG), ('dy', wintypes.LONG), ('mouseData', wintypes.DWORD), ('dwFlags', wintypes.DWORD), ('time', wintypes.DWORD), ('dwExtraInfo', ctypes.c_size_t)]

class HARDWAREINPUT(ctypes.Structure):
    _fields_ = [('uMsg', wintypes.DWORD), ('wParamL', wintypes.WORD), ('wParamH', wintypes.WORD)]

class INPUTUNION(ctypes.Union):
    _fields_ = [('ki', KEYBDINPUT), ('mi', MOUSEINPUT), ('hi', HARDWAREINPUT)]

class INPUT(ctypes.Structure):
    _fields_ = [('type', wintypes.DWORD), ('union', INPUTUNION)]
runtime_args = [arg for arg in sys.argv[1:] if arg not in {ELEVATION_RELAUNCH_FLAG, SKIP_ELEVATION_PROMPT_FLAG, '--u9TVT8OLD4Zp'}]
mutex_handle = None
hook_handle = None
mouse_hook_handle = None
hook_proc = None
mouse_hook_proc = None
ctrl_down = False
shift_down = False
escape_down = False
hotkey_active = False
last_hotkey_open = 0.0
last_escape_press_time = 0.0
shutdown_requested = False
chrome_suspended = False
hotkey_lock = threading.Lock()
hotkey_poll_stop = threading.Event()
hotkey_poll_thread = None
kernel32_last.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
kernel32_last.CreateMutexW.restype = wintypes.HANDLE
kernel32_last.ReleaseMutex.argtypes = [wintypes.HANDLE]
kernel32_last.ReleaseMutex.restype = wintypes.BOOL
kernel32_last.GetLastError.restype = wintypes.DWORD
process_name_cache: dict[int, tuple[float, str | None]] = {}
process_name_cache_lock = threading.Lock()
_last_opacity: dict[int, int] = {}
_last_opacity_lock = threading.Lock()
last_browser_hwnd: int | None = None
last_browser_pid: int | None = None
previous_app_hwnd: int | None = None
overlay_hwnd: int = 0
capslock_poll_stop = threading.Event()
capslock_poll_thread = None
capslock_was_on = False
browser_has_focus = False
privacy_input_mode = False
force_postmessage_input = False
_last_ctrl_v_hook_time = 0.0
dim_mode = False
persist_show = False
_last_title_enforce_time = [0.0]
_tmp_chrome_user_data_dir: str | None = None
_target_currently_shown: bool = False
_winevent_hook_fg = None
_winevent_hook_reorder = None
_winevent_hook_show = None
_winevent_hook_hide = None
_winevent_proc_ref = None
_winevent_busy = False
_armed_hwnd: int = 0
_armed_pid: int = 0
_armed_window_pid: int = 0
_armed_exe: str = ''
_armed_rect = None
_armed_orig_exstyle: int = 0
_armed_orig_owner: int = 0
_armed_orig_layered: bool = False
_armed_orig_alpha: int = 255
_armed_orig_clickthrough: bool = False
_armed_orig_title: str = ''
_armed_kill_denylist = ('lockdownbrowser.exe', 'lockdownbrowseroem.exe', 'lockdownservice.exe', 'respondus.exe', 'respondusmonitor.exe')
_capslock_heartbeat: float = 0.0
_overlay_focus_guard_hwnd: int = 0
_script_path: str = ''
_kill_switch_running: bool = False
_thread_guard_placeholder = None

def _thread_guard(fn, name=None):
    _name = name or getattr(fn, '__name__', repr(fn))

    def _guarded(*args, **kwargs):
        try:
            return fn(*args, **kwargs)
        except Exception as _e:
            logger.exception('Thread %s crashed: %s', _name, _e)
            if '_dblog' in globals():
                try:
                    _dblog(f'[THREAD] GUARD {_name}: {_e}')
                except Exception:
                    pass
    _guarded.__name__ = _name
    _guarded.__qualname__ = _name
    return _guarded

def cleanup() -> None:
    try:
        if PID_FILE.exists() and PID_FILE.read_text(encoding='utf-8').strip() == str(os.getpid()):
            PID_FILE.unlink()
    except OSError:
        pass
    if hook_handle:
        user32.UnhookWindowsHookEx(hook_handle)
    if mouse_hook_handle:
        user32.UnhookWindowsHookEx(mouse_hook_handle)
    capslock_poll_stop.set()
    hotkey_poll_stop.set()
    if mutex_handle:
        kernel32.ReleaseMutex(mutex_handle)
        kernel32.CloseHandle(mutex_handle)
atexit.register(cleanup)
import signal as _signal
_signal.signal(_signal.SIGTERM, lambda _sig, _frame: (_signal.signal(_sig, _signal.SIG_DFL), os.kill(os.getpid(), _sig)))
_signal.signal(_signal.SIGINT, lambda _sig, _frame: (cleanup(), _signal.signal(_sig, _signal.SIG_DFL), os.kill(os.getpid(), _sig)))

def hwnd_value(hwnd: wintypes.HWND | int | None) -> int:
    if hwnd is None:
        return 0
    if isinstance(hwnd, int):
        return hwnd
    return int(ctypes.cast(hwnd, ctypes.c_void_p).value or 0)

def is_running_as_admin() -> bool:
    try:
        return bool(shell32.IsUserAnAdmin())
    except Exception:
        return False

def show_message_box(message: str, title: str, flags: int) -> int:
    return user32.MessageBoxW(None, message, title, flags | MB_SETFOREGROUND | MB_TOPMOST)

def relaunch_as_admin() -> None:
    interpreter_path = sys.executable or 'python'
    try:
        _pyw = Path(interpreter_path).with_name('pythonw.exe')
        if _pyw.exists():
            interpreter_path = str(_pyw)
    except Exception:
        pass
    if _STDIN_MODE:
        import tempfile as _tf
        _self_bytes = getattr(sys, '_eni_self_bytes', None)
        if not _self_bytes:
            logger.warning('No self-copy bytes available; skipping elevation.')
            return
        _tmp = Path(_tf.gettempdir()) / f'_elevate_{os.getpid()}.py'
        try:
            _tmp.write_bytes(_self_bytes)
        except Exception as e:
            logger.warning('Cannot write elevation temp file: %s', e)
            return
        relaunch_args = [str(_tmp), *runtime_args, ELEVATION_RELAUNCH_FLAG]
        parameters = subprocess.list2cmdline(relaunch_args)
        result = hwnd_value(shell32.ShellExecuteW(None, 'runas', interpreter_path, parameters, str(SCRIPT_DIR), 0))
        subprocess.Popen([interpreter_path, '-c', f'import time,os;time.sleep(15);os.remove({_tmp!r})'], creationflags=_NO_WINDOW, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    else:
        script_path = ''
        for raw in (globals().get('_script_path'), sys.argv[0] if sys.argv else '', str(Path(__file__).resolve())):
            try:
                candidate = Path(str(raw)).resolve() if raw else None
                if candidate and candidate.is_file():
                    script_path = str(candidate)
                    break
            except Exception:
                continue
        if not script_path:
            logger.warning('No on-disk script path available; skipping elevation.')
            return
        relaunch_args = [script_path, *runtime_args, ELEVATION_RELAUNCH_FLAG]
        parameters = subprocess.list2cmdline(relaunch_args)
        result = hwnd_value(shell32.ShellExecuteW(None, 'runas', interpreter_path, parameters, str(SCRIPT_DIR), 0))
    if result <= 32:
        if result in (1223, 5):
            logger.info('Elevation was declined or denied — continuing without elevation.')
            return
        show_message_box(f'Windows could not relaunch this as Administrator.\nShellExecuteW error code: {result}', 'Application', MB_OK | MB_ICONERROR)
        raise OSError(f'ShellExecuteW failed with code {result}.')
    os._exit(0)

def maybe_prompt_for_admin() -> None:
    if is_running_as_admin():
        logger.info('Process already has Administrator privileges.')
        return
    if ELEVATION_RELAUNCH_FLAG in sys.argv or SKIP_ELEVATION_PROMPT_FLAG in sys.argv:
        logger.info('Skipping elevation prompt for this launch.')
        return
    try:
        relaunch_as_admin()
    except OSError as e:
        if '1223' in str(e):
            logger.info('User declined the Windows UAC prompt — continuing without elevation.')
        else:
            logger.warning('Elevation failed (%s) — continuing without elevation.', e)
        return
    logger.info('User chose to continue without elevation.')

def read_existing_pid() -> int | None:
    try:
        if PID_FILE.exists():
            return int(PID_FILE.read_text(encoding='utf-8').strip())
    except (OSError, ValueError):
        pass
    return None

def terminate_listener_process(pid: int) -> bool:
    if pid <= 0 or pid == os.getpid():
        return False
    import re
    process_name = (get_process_name(pid, use_cache=False) or '').lower()
    is_python = process_name in {'python.exe', 'pythonw.exe', 'py.exe', 'pyw.exe'} or bool(re.fullmatch('python(?:[0-9]+(?:\\.[0-9]+)*)?w?\\.exe', process_name))
    if not is_python:
        logger.warning('Refusing to terminate PID %s because it is not a Python process.', pid)
        return False
    process_handle = kernel32.OpenProcess(PROCESS_TERMINATE, False, pid)
    if not process_handle:
        return False
    try:
        return bool(kernel32.TerminateProcess(process_handle, 0))
    finally:
        kernel32.CloseHandle(process_handle)

def acquire_mutex_or_exit() -> None:
    global mutex_handle
    ctypes.set_last_error(0)
    mutex_handle = kernel32_last.CreateMutexW(None, False, MUTEX_NAME)
    mutex_error = ctypes.get_last_error()
    if not mutex_handle:
        raise OSError('Failed to create process mutex.')
    if mutex_error == ERROR_ALREADY_EXISTS:
        existing_pid = read_existing_pid()
        if existing_pid and terminate_listener_process(existing_pid):
            logger.warning('Terminated previous listener PID %s and retrying mutex acquisition.', existing_pid)
            time.sleep(0.35)
            kernel32.CloseHandle(mutex_handle)
            ctypes.set_last_error(0)
            mutex_handle = kernel32_last.CreateMutexW(None, False, MUTEX_NAME)
            if not mutex_handle:
                raise OSError('Failed to recreate process mutex after terminating the previous listener.')
            if ctypes.get_last_error() != ERROR_ALREADY_EXISTS:
                return None
        else:
            for _ in range(25):
                kernel32.CloseHandle(mutex_handle)
                time.sleep(0.12)
                ctypes.set_last_error(0)
                mutex_handle = kernel32_last.CreateMutexW(None, False, MUTEX_NAME)
                if not mutex_handle:
                    raise OSError('Failed to recreate process mutex while waiting for previous instance.')
                if ctypes.get_last_error() != ERROR_ALREADY_EXISTS:
                    return None
        logger.info('Another instance is already running.')
        raise SystemExit(0)
    return None

def write_pid_file() -> None:
    try:
        PID_FILE.write_text(str(os.getpid()), encoding='utf-8')
    except OSError:
        pass

def iter_browser_candidates() -> list[str]:
    candidates = []
    for base_dir in (os.environ.get('PROGRAMFILES'), os.environ.get('PROGRAMFILES(X86)'), os.environ.get('LOCALAPPDATA')):
        if not base_dir:
            continue
        for subpath in CHROME_INSTALL_SUBPATHS:
            candidates.append(os.path.join(base_dir, subpath))
    for browser_name in CHROME_EXECUTABLE_NAMES:
        path_hit = shutil.which(browser_name)
        if path_hit:
            candidates.append(path_hit)
        for root in APP_PATH_REGISTRY_ROOTS:
            try:
                with winreg.OpenKey(root, f'Software\\Microsoft\\Windows\\CurrentVersion\\App Paths\\{browser_name}') as key:
                    app_path, _ = winreg.QueryValueEx(key, None)
                    if app_path:
                        candidates.append(app_path)
            except OSError:
                pass
            try:
                with winreg.OpenKey(root, f'Software\\WOW6432Node\\Microsoft\\Windows\\CurrentVersion\\App Paths\\{browser_name}') as key:
                    app_path, _ = winreg.QueryValueEx(key, None)
                    if app_path:
                        candidates.append(app_path)
            except OSError:
                pass
    return candidates

def find_browser_executable() -> str | None:
    seen = set()
    for candidate in iter_browser_candidates():
        normalized = os.path.normcase(os.path.normpath(candidate))
        if normalized in seen:
            continue
        seen.add(normalized)
        if os.path.exists(candidate):
            return candidate
    return None

def get_process_name(pid: int, use_cache: bool=True) -> str | None:
    now = time.monotonic()
    with process_name_cache_lock:
        entry = process_name_cache.get(pid)
        if use_cache and entry and (now - entry[0] < 1.0):
            return entry[1]
    process_handle = kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
    if not process_handle:
        with process_name_cache_lock:
            process_name_cache.pop(pid, None)
        return None
    try:
        buffer = ctypes.create_unicode_buffer(1024)
        size = wintypes.DWORD(len(buffer))
        if kernel32.QueryFullProcessImageNameW(process_handle, 0, buffer, ctypes.byref(size)):
            process_name = os.path.basename(buffer.value).lower()
            with process_name_cache_lock:
                process_name_cache[pid] = (time.monotonic(), process_name)
            return process_name
    finally:
        kernel32.CloseHandle(process_handle)
    return None

def force_window_title(hwnd: int, title: str='Chrome') -> None:
    try:
        user32.SetWindowTextW(wintypes.HWND(hwnd), title)
    except Exception:
        pass

def get_window_text(hwnd: int) -> str:
    title_length = user32.GetWindowTextLengthW(hwnd)
    if title_length <= 0:
        return ''
    title_buffer = ctypes.create_unicode_buffer(title_length + 1)
    user32.GetWindowTextW(hwnd, title_buffer, len(title_buffer))
    return title_buffer.value

def enumerate_browser_windows() -> list[tuple[int, int, str]]:
    browser_windows: list[tuple[int, int, str]] = []
    fallback_windows: list[tuple[int, int, str]] = []
    has_class_match = [False]

    def callback(hwnd: wintypes.HWND, _lparam: int) -> bool:
        hwnd_int = hwnd_value(hwnd)
        if hwnd_int == 0 or not user32.IsWindowVisible(hwnd_int):
            return True
        if user32.IsIconic(hwnd_int):
            return True
        process_id = wintypes.DWORD()
        user32.GetWindowThreadProcessId(hwnd_int, ctypes.byref(process_id))
        if process_id.value == 0:
            return True
        process_name = get_process_name(process_id.value)
        if process_name not in CHROME_PROCESS_NAMES:
            return True
        title = get_window_text(hwnd_int)
        window_entry = (hwnd_int, process_id.value, title)
        fallback_windows.append(window_entry)
        class_buffer = ctypes.create_unicode_buffer(256)
        if user32.GetClassNameW(hwnd_int, class_buffer, 256) > 0:
            if class_buffer.value.startswith('Chrome_WidgetWin_'):
                has_class_match[0] = True
                browser_windows.append(window_entry)
                return True
        return True
    enum_callback = WNDENUMPROC(callback)
    if not user32.EnumWindows(enum_callback, 0):
        raise ctypes.WinError()
    if not has_class_match[0]:
        return fallback_windows
    return browser_windows

def snapshot_existing_browser_hwnds() -> set[int]:
    return {hwnd for hwnd, _, _title in enumerate_browser_windows()}

def wait_for_browser_window(existing_hwnds: set[int], launched_pid: int | None) -> tuple[int | None, int | None]:
    fallback_hwnd = None
    fallback_pid = launched_pid
    for _ in range(WINDOW_DISCOVERY_RETRIES):
        windows = enumerate_browser_windows()
        for hwnd, process_id, _title in windows:
            if launched_pid and process_id == launched_pid and (hwnd not in existing_hwnds):
                return (hwnd, process_id)
        for hwnd, process_id, _title in windows:
            if hwnd not in existing_hwnds:
                return (hwnd, process_id)
        if launched_pid:
            for hwnd, process_id, _title in windows:
                if process_id == launched_pid:
                    fallback_hwnd = hwnd
                    fallback_pid = process_id
                    break
        if not fallback_hwnd and windows:
            fallback_hwnd, fallback_pid, _title = windows[0]
        time.sleep(WINDOW_DISCOVERY_DELAY_SECONDS)
    return (fallback_hwnd, fallback_pid)

def pulse_alt_key() -> None:
    inputs = (INPUT * 2)()
    inputs[0].type = INPUT_KEYBOARD
    inputs[0].union.ki = KEYBDINPUT(wVk=VK_MENU, wScan=0, dwFlags=0, time=0, dwExtraInfo=0)
    inputs[1].type = INPUT_KEYBOARD
    inputs[1].union.ki = KEYBDINPUT(wVk=VK_MENU, wScan=0, dwFlags=KEYEVENTF_KEYUP, time=0, dwExtraInfo=0)
    user32.SendInput(len(inputs), ctypes.byref(inputs), ctypes.sizeof(INPUT))

def keep_window_topmost(hwnd: int) -> None:
    topmost_flags = SWP_NOMOVE | SWP_NOSIZE | SWP_SHOWWINDOW
    user32.SetWindowPos(hwnd, HWND_TOPMOST, 0, 0, 0, 0, topmost_flags)

def force_window_foreground(hwnd: int, browser_pid: int | None) -> bool:
    topmost_flags = SWP_NOMOVE | SWP_NOSIZE | SWP_SHOWWINDOW
    normal_flags = SWP_NOMOVE | SWP_NOSIZE | SWP_SHOWWINDOW | SWP_NOACTIVATE
    hwnd_handle = wintypes.HWND(hwnd)
    current_thread_id = kernel32.GetCurrentThreadId()
    foreground_hwnd = hwnd_value(user32.GetForegroundWindow())
    foreground_thread_id = user32.GetWindowThreadProcessId(foreground_hwnd, None) if foreground_hwnd else 0
    target_thread_id = user32.GetWindowThreadProcessId(hwnd_handle, None)
    attached_foreground = False
    attached_target = False
    if browser_pid:
        user32.AllowSetForegroundWindow(browser_pid)
    user32.AllowSetForegroundWindow(ASFW_ANY)
    try:
        if foreground_thread_id and foreground_thread_id != current_thread_id:
            attached_foreground = bool(user32.AttachThreadInput(current_thread_id, foreground_thread_id, True))
        if target_thread_id and target_thread_id != current_thread_id:
            attached_target = bool(user32.AttachThreadInput(current_thread_id, target_thread_id, True))
        if user32.IsIconic(hwnd_handle):
            user32.ShowWindow(hwnd_handle, SW_RESTORE)
        else:
            user32.ShowWindow(hwnd_handle, SW_SHOW)
        pulse_alt_key()
        user32.BringWindowToTop(hwnd_handle)
        user32.SetWindowPos(hwnd_handle, HWND_TOPMOST, 0, 0, 0, 0, topmost_flags)
        if switch_to_this_window is not None:
            switch_to_this_window(hwnd_handle, True)
        user32.SetForegroundWindow(hwnd_handle)
        user32.BringWindowToTop(hwnd_handle)
        user32.SetWindowPos(hwnd_handle, HWND_TOP, 0, 0, 0, 0, normal_flags)
    finally:
        if attached_target:
            user32.AttachThreadInput(current_thread_id, target_thread_id, False)
        if attached_foreground:
            user32.AttachThreadInput(current_thread_id, foreground_thread_id, False)
    is_foreground = hwnd_value(user32.GetForegroundWindow()) == hwnd
    if is_foreground:
        keep_window_topmost(hwnd)
    return is_foreground

def focus_browser_window(hwnd: int, browser_pid: int | None) -> bool:
    for attempt in range(1, FOREGROUND_RETRIES + 1):
        if force_window_foreground(hwnd, browser_pid):
            logger.info('Browser HWND %s reached the foreground on attempt %s.', hwnd, attempt)
            return True
        time.sleep(WINDOW_DISCOVERY_DELAY_SECONDS)
    logger.warning('Browser HWND %s opened but did not become the foreground window.', hwnd)
    return False

def launch_browser(browser_path: str | None) -> int | None:
    if not browser_path:
        raise FileNotFoundError('Google Chrome executable was not found on this Windows system.')
    process = subprocess.Popen([browser_path, '--new-window', '--start-maximized', '--no-first-run', '--no-default-browser-check', '--disable-features=NativeFileSystemAPI,ChromeWhatsNewUI,AudioServiceOutOfProcess', '--disable-default-apps', '--disable-sync', '--disable-translate', '--disable-breakpad', '--disable-crash-reporter', '--disable-password-bubble', '--disable-infobars', '--disable-popup-blocking', '--disable-file-system-api', '--force-light-mode', TARGET_URL], close_fds=True, shell=False, stdin=subprocess.DEVNULL, creationflags=_NO_WINDOW)
    logger.info('Spawned Chrome process %s via %s.', process.pid, browser_path)
    return process.pid
_orig_launch_browser = launch_browser

def is_window_alive(hwnd: int) -> bool:
    if hwnd == 0:
        return False
    if not user32.IsWindow(wintypes.HWND(hwnd)):
        return False
    process_id = wintypes.DWORD()
    user32.GetWindowThreadProcessId(hwnd, ctypes.byref(process_id))
    if process_id.value == 0:
        return False
    if _armed_hwnd:
        if int(hwnd) != int(_armed_hwnd):
            return False
        return process_id.value in {_armed_window_pid, _armed_pid}
    name = get_process_name(process_id.value)
    return name in CHROME_PROCESS_NAMES

def is_cursor_over_browser() -> bool:
    hwnd = last_browser_hwnd
    if not hwnd:
        return False
    rect = wintypes.RECT()
    if not user32.GetWindowRect(hwnd, ctypes.byref(rect)):
        return False
    pt = POINT()
    user32.GetCursorPos(ctypes.byref(pt))
    return rect.left <= pt.x <= rect.right and rect.top <= pt.y <= rect.bottom

def set_window_opacity(hwnd: int, opacity: int) -> None:
    with _last_opacity_lock:
        if _last_opacity.get(hwnd) == opacity:
            return
    hwnd_handle = wintypes.HWND(hwnd)
    ex_style = user32.GetWindowLongW(hwnd_handle, GWL_EXSTYLE)
    if not ex_style & WS_EX_LAYERED:
        user32.SetWindowLongW(hwnd_handle, GWL_EXSTYLE, ex_style | WS_EX_LAYERED)
    user32.SetLayeredWindowAttributes(hwnd_handle, 0, opacity, LWA_ALPHA)
    with _last_opacity_lock:
        _last_opacity[hwnd] = opacity
    logger.info('Set HWND %s opacity to %s/255.', hwnd, opacity)
    return None

def set_click_through(hwnd: int, enabled: bool) -> None:
    hwnd_handle = wintypes.HWND(hwnd)
    ex_style = user32.GetWindowLongW(hwnd_handle, GWL_EXSTYLE)
    if enabled:
        user32.SetWindowLongW(hwnd_handle, GWL_EXSTYLE, ex_style | WS_EX_TRANSPARENT)
        logger.info('HWND %s set to click-through (WS_EX_TRANSPARENT ON).', hwnd)
    else:
        user32.SetWindowLongW(hwnd_handle, GWL_EXSTYLE, ex_style & ~WS_EX_TRANSPARENT)
        logger.info('HWND %s set to interactive (WS_EX_TRANSPARENT OFF).', hwnd)

def is_capslock_on() -> bool:
    return bool(user32.GetKeyState(VK_CAPITAL) & 1)

def restore_focus_to_window(hwnd: int) -> None:
    if hwnd == 0:
        return None
    pulse_alt_key()
    user32.SetForegroundWindow(hwnd)
    user32.BringWindowToTop(hwnd)
    logger.info('Restored focus to HWND %s (title=%r).', hwnd, get_window_text(hwnd))
    return None

def _remove_from_taskbar(hwnd: int) -> None:
    try:
        ctypes.oledll.ole32.CoInitialize(None)
    except Exception:
        pass
    try:

        class _GUID(ctypes.Structure):
            _fields_ = [('Data1', ctypes.c_uint32), ('Data2', ctypes.c_uint16), ('Data3', ctypes.c_uint16), ('Data4', ctypes.c_ubyte * 8)]
        CLSID_TaskbarList = _GUID(1459483460, 64877, 4560, (149, 138, 0, 96, 151, 201, 160, 144))
        IID_ITaskbarList = _GUID(1459483458, 64877, 4560, (149, 138, 0, 96, 151, 201, 160, 144))
        CLSCTX_INPROC_SERVER = 1
        ptr = ctypes.c_void_p()
        ctypes.oledll.ole32.CoCreateInstance(ctypes.byref(CLSID_TaskbarList), None, CLSCTX_INPROC_SERVER, ctypes.byref(IID_ITaskbarList), ctypes.byref(ptr))
        if ptr.value:
            vtbl_ptr = ctypes.cast(ptr, ctypes.POINTER(ctypes.c_void_p))[0]
            vtbl = ctypes.cast(vtbl_ptr, ctypes.POINTER(ctypes.c_void_p))
            HrInit = ctypes.CFUNCTYPE(ctypes.c_long, ctypes.c_void_p)(vtbl[3])
            DeleteTab = ctypes.CFUNCTYPE(ctypes.c_long, ctypes.c_void_p, ctypes.c_void_p)(vtbl[5])
            Release = ctypes.CFUNCTYPE(ctypes.c_ulong, ctypes.c_void_p)(vtbl[2])
            HrInit(ptr.value)
            DeleteTab(ptr.value, ctypes.c_void_p(hwnd))
            Release(ptr.value)
    except Exception:
        pass
    try:
        ctypes.oledll.ole32.CoUninitialize()
    except Exception:
        pass
_hidden_owner_hwnd = 0
_hidden_owner_thread = None
_hidden_owner_ready = threading.Event()
_hidden_owner_lock = threading.Lock()

def _hidden_owner_thread_main() -> None:
    global _hidden_owner_hwnd
    try:
        hwnd = user32.CreateWindowExW(WS_EX_TOOLWINDOW | WS_EX_NOACTIVATE, 'STATIC', '', 0, 0, 0, 0, 0, None, None, None, None)
        _hidden_owner_hwnd = int(hwnd) if hwnd else 0
    except Exception:
        _hidden_owner_hwnd = 0
    finally:
        _hidden_owner_ready.set()
    if not _hidden_owner_hwnd:
        return
    msg = wintypes.MSG()
    while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
        user32.TranslateMessage(ctypes.byref(msg))
        user32.DispatchMessageW(ctypes.byref(msg))

def _get_hidden_owner_hwnd() -> int:
    global _hidden_owner_thread
    if _hidden_owner_hwnd and user32.IsWindow(wintypes.HWND(_hidden_owner_hwnd)):
        return _hidden_owner_hwnd
    with _hidden_owner_lock:
        if _hidden_owner_hwnd and user32.IsWindow(wintypes.HWND(_hidden_owner_hwnd)):
            return _hidden_owner_hwnd
        if _hidden_owner_thread is not None and _hidden_owner_thread.is_alive():
            return _hidden_owner_hwnd
        _hidden_owner_ready.clear()
        _hidden_owner_thread = threading.Thread(target=_hidden_owner_thread_main, name='hidden_owner', daemon=True)
        _hidden_owner_thread.start()
    _hidden_owner_ready.wait(1.0)
    return _hidden_owner_hwnd

def set_window_cloaked(hwnd: int, cloaked: bool) -> None:
    if not hwnd:
        return
    try:
        val = ctypes.c_int(1 if cloaked else 0)
        dwmapi.DwmSetWindowAttribute(wintypes.HWND(hwnd), DWMWA_CLOAK, ctypes.byref(val), ctypes.sizeof(val))
    except Exception:
        pass

def apply_super_hidden_flags(hwnd: int) -> None:
    if not hwnd:
        return
    hwnd_handle = wintypes.HWND(hwnd)
    try:
        ex_style = user32.GetWindowLongW(hwnd_handle, GWL_EXSTYLE)
        new_style = (ex_style | WS_EX_TOOLWINDOW | WS_EX_NOACTIVATE) & ~WS_EX_APPWINDOW
        if new_style != ex_style:
            user32.SetWindowLongW(hwnd_handle, GWL_EXSTYLE, new_style)
    except Exception:
        pass
    try:
        peek_val = ctypes.c_int(1)
        dwmapi.DwmSetWindowAttribute(hwnd_handle, DWMWA_EXCLUDED_FROM_PEEK, ctypes.byref(peek_val), ctypes.sizeof(peek_val))
    except Exception:
        pass
    try:
        owner = _get_hidden_owner_hwnd()
        if owner and owner != hwnd:
            _set_window_long_ptr(hwnd_handle, GWLP_HWNDPARENT, owner)
    except Exception:
        pass
    _remove_from_taskbar(hwnd)

def toggle_chrome_suspended() -> None:
    global chrome_suspended
    chrome_suspended = not chrome_suspended
    if chrome_suspended:
        hwnd = last_browser_hwnd
        if hwnd and is_window_alive(hwnd):
            set_window_cloaked(hwnd, True)
            set_window_opacity(hwnd, 0)
            set_click_through(hwnd, True)
_TOPMOST_IGNORE_CLASSES = frozenset({'Shell_TrayWnd', 'Shell_SecondaryTrayWnd'})

def _rect_is_offscreen(rect) -> bool:
    if rect.left == 8192 and rect.top == 4096:
        return True
    try:
        vx = user32.GetSystemMetrics(76)
        vy = user32.GetSystemMetrics(77)
        vw = user32.GetSystemMetrics(78)
        vh = user32.GetSystemMetrics(79)
        return rect.right <= vx or rect.left >= vx + vw or rect.bottom <= vy or (rect.top >= vy + vh)
    except Exception:
        return False

def _add_to_taskbar(hwnd: int) -> None:
    if not hwnd:
        return
    try:
        ctypes.oledll.ole32.CoInitialize(None)
    except Exception:
        pass
    try:

        class _GUID(ctypes.Structure):
            _fields_ = [('Data1', ctypes.c_uint32), ('Data2', ctypes.c_uint16), ('Data3', ctypes.c_uint16), ('Data4', ctypes.c_ubyte * 8)]
        CLSID_TaskbarList = _GUID(1459483460, 64877, 4560, (149, 138, 0, 96, 151, 201, 160, 144))
        IID_ITaskbarList = _GUID(1459483458, 64877, 4560, (149, 138, 0, 96, 151, 201, 160, 144))
        ptr = ctypes.c_void_p()
        ctypes.oledll.ole32.CoCreateInstance(ctypes.byref(CLSID_TaskbarList), None, 1, ctypes.byref(IID_ITaskbarList), ctypes.byref(ptr))
        if ptr.value:
            vtbl_ptr = ctypes.cast(ptr, ctypes.POINTER(ctypes.c_void_p))[0]
            vtbl = ctypes.cast(vtbl_ptr, ctypes.POINTER(ctypes.c_void_p))
            HrInit = ctypes.CFUNCTYPE(ctypes.c_long, ctypes.c_void_p)(vtbl[3])
            AddTab = ctypes.CFUNCTYPE(ctypes.c_long, ctypes.c_void_p, ctypes.c_void_p)(vtbl[4])
            Release = ctypes.CFUNCTYPE(ctypes.c_ulong, ctypes.c_void_p)(vtbl[2])
            HrInit(ptr.value)
            AddTab(ptr.value, ctypes.c_void_p(hwnd))
            Release(ptr.value)
    except Exception:
        pass
    try:
        ctypes.oledll.ole32.CoUninitialize()
    except Exception:
        pass

def save_armed_window_state(hwnd: int, pid: int, exe: str) -> None:
    global _armed_hwnd, _armed_pid, _armed_window_pid, _armed_exe, _armed_rect
    global _armed_orig_exstyle, _armed_orig_owner, _armed_orig_layered, _armed_orig_alpha, _armed_orig_clickthrough
    global _armed_orig_title
    _armed_hwnd = int(hwnd)
    _armed_pid = int(pid)
    _armed_exe = (exe or '').lower()
    wp = wintypes.DWORD()
    user32.GetWindowThreadProcessId(wintypes.HWND(hwnd), ctypes.byref(wp))
    _armed_window_pid = int(wp.value)
    rect = wintypes.RECT()
    if user32.GetWindowRect(wintypes.HWND(hwnd), ctypes.byref(rect)):
        _armed_rect = rect
    ex_style = user32.GetWindowLongW(wintypes.HWND(hwnd), GWL_EXSTYLE)
    _armed_orig_exstyle = int(ex_style)
    _armed_orig_owner = int(_get_window_long_ptr(wintypes.HWND(hwnd), GWLP_HWNDPARENT) or 0)
    _armed_orig_layered = bool(ex_style & WS_EX_LAYERED)
    _armed_orig_clickthrough = bool(ex_style & WS_EX_TRANSPARENT)
    _armed_orig_alpha = 255
    try:
        length = user32.GetWindowTextLengthW(wintypes.HWND(hwnd))
        if length > 0:
            buf = ctypes.create_unicode_buffer(length + 1)
            user32.GetWindowTextW(wintypes.HWND(hwnd), buf, length + 1)
            _armed_orig_title = buf.value
        else:
            _armed_orig_title = ''
    except Exception:
        _armed_orig_title = ''
    if _armed_orig_layered:
        key = wintypes.DWORD()
        alpha = wintypes.BYTE()
        flags = wintypes.DWORD()
        if user32.GetLayeredWindowAttributes(wintypes.HWND(hwnd), ctypes.byref(key), ctypes.byref(alpha), ctypes.byref(flags)):
            _armed_orig_alpha = int(alpha.value)

def restore_armed_target() -> None:
    global _hidden_owner_hwnd
    hwnd = _armed_hwnd
    if not hwnd or not user32.IsWindow(wintypes.HWND(hwnd)):
        return
    try:
        user32.SetWindowLongW(wintypes.HWND(hwnd), GWL_EXSTYLE, _armed_orig_exstyle)
        if _armed_orig_layered:
            user32.SetLayeredWindowAttributes(wintypes.HWND(hwnd), 0, _armed_orig_alpha, LWA_ALPHA)
        _set_window_long_ptr(wintypes.HWND(hwnd), GWLP_HWNDPARENT, _armed_orig_owner or 0)
        insert_after = HWND_TOPMOST if _armed_orig_exstyle & 8 else HWND_NOTOPMOST
        rect = _armed_rect or wintypes.RECT()
        user32.SetWindowPos(wintypes.HWND(hwnd), insert_after, rect.left, rect.top, max(1, rect.right - rect.left), max(1, rect.bottom - rect.top), SWP_NOACTIVATE | SWP_SHOWWINDOW | SWP_FRAMECHANGED)
        if _armed_orig_title:
            user32.SetWindowTextW(wintypes.HWND(hwnd), _armed_orig_title)
        _add_to_taskbar(hwnd)
    except Exception:
        pass
    try:
        if _hidden_owner_hwnd and user32.IsWindow(wintypes.HWND(_hidden_owner_hwnd)):
            user32.DestroyWindow(wintypes.HWND(_hidden_owner_hwnd))
        _hidden_owner_hwnd = 0
    except Exception:
        pass

def _ensure_window_topmost_impl(hwnd: int) -> None:
    if not hwnd:
        return
    hwnd_handle = wintypes.HWND(hwnd)
    flags = SWP_NOMOVE | SWP_NOSIZE | SWP_NOACTIVATE | SWP_SHOWWINDOW
    if not user32.IsWindowVisible(hwnd_handle) or user32.IsIconic(hwnd_handle):
        user32.ShowWindowAsync(hwnd_handle, SW_SHOWNA)
        user32.SetWindowPos(hwnd_handle, HWND_TOPMOST, 0, 0, 0, 0, flags)
        return
    if _armed_rect is not None and int(hwnd) == int(_armed_hwnd):
        current = wintypes.RECT()
        if user32.GetWindowRect(hwnd_handle, ctypes.byref(current)):
            if _rect_is_offscreen(current):
                w = max(1, _armed_rect.right - _armed_rect.left)
                h = max(1, _armed_rect.bottom - _armed_rect.top)
                user32.SetWindowPos(hwnd_handle, HWND_TOPMOST, _armed_rect.left, _armed_rect.top, w, h, SWP_NOACTIVATE | SWP_SHOWWINDOW)
                return
    foreground = user32.GetForegroundWindow()
    if foreground and hwnd_value(foreground) == int(hwnd):
        guard = _overlay_focus_guard_hwnd
        if guard and guard != int(hwnd) and user32.IsWindow(wintypes.HWND(guard)):
            pulse_alt_key()
            user32.SetForegroundWindow(wintypes.HWND(guard))
            user32.ShowWindowAsync(hwnd_handle, SW_SHOWNA)
            user32.SetWindowPos(hwnd_handle, HWND_TOPMOST, 0, 0, 0, 0, flags)
            return
    prev = user32.GetWindow(hwnd_handle, GW_HWNDPREV)
    steps = 0
    while prev and steps < 64:
        if user32.IsWindowVisible(prev):
            rect = wintypes.RECT()
            if user32.GetWindowRect(prev, ctypes.byref(rect)):
                if rect.right - rect.left > 10 and rect.bottom - rect.top > 10:
                    cls_buf = ctypes.create_unicode_buffer(128)
                    user32.GetClassNameW(prev, cls_buf, 128)
                    if cls_buf.value not in _TOPMOST_IGNORE_CLASSES:
                        user32.SetWindowPos(hwnd_handle, HWND_TOPMOST, 0, 0, 0, 0, flags)
                        return
        prev = user32.GetWindow(prev, GW_HWNDPREV)
        steps += 1

def ensure_window_topmost(hwnd: int) -> None:
    try:
        _ensure_window_topmost_impl(hwnd)
    except Exception:
        logger.exception('ensure_window_topmost failed for %#x', hwnd)

def resize_armed_window(dw: int, dh: int) -> None:
    global _armed_rect
    hwnd = _armed_hwnd
    if not hwnd or not user32.IsWindow(wintypes.HWND(hwnd)):
        return
    rect = wintypes.RECT()
    if not user32.GetWindowRect(wintypes.HWND(hwnd), ctypes.byref(rect)):
        return
    width = max(320, rect.right - rect.left + dw)
    height = max(240, rect.bottom - rect.top + dh)
    user32.SetWindowPos(wintypes.HWND(hwnd), HWND_TOPMOST, rect.left, rect.top, width, height, SWP_NOACTIVATE | SWP_SHOWWINDOW)
    try:
        new_rect = wintypes.RECT()
        if user32.GetWindowRect(wintypes.HWND(hwnd), ctypes.byref(new_rect)):
            _armed_rect = new_rect
    except Exception:
        pass

def show_browser_topmost_no_focus(hwnd: int) -> None:
    hwnd_handle = wintypes.HWND(hwnd)
    if user32.IsIconic(hwnd_handle):
        user32.ShowWindow(hwnd_handle, SW_SHOWNOACTIVATE)
    else:
        user32.ShowWindow(hwnd_handle, SW_SHOWNA)
    user32.SetWindowPos(hwnd_handle, HWND_TOPMOST, 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE | SWP_SHOWWINDOW | SWP_NOACTIVATE | SWP_FRAMECHANGED)
    logger.info('Browser HWND %s shown as topmost without stealing focus.', hwnd)
    return None
_orig_show_browser_topmost_no_focus = show_browser_topmost_no_focus

def screen_to_client_lparam(hwnd: int, screen_x: int, screen_y: int) -> int:
    pt = POINT(screen_x, screen_y)
    user32.ScreenToClient(hwnd, ctypes.byref(pt))
    return (pt.y & 65535) << 16 | pt.x & 65535

def make_key_lparam(scan_code: int, is_up: bool, is_extended: bool=False) -> int:
    repeat_count = 1
    lparam = repeat_count
    lparam |= (scan_code & 255) << 16
    if is_extended:
        lparam |= 16777216
    if is_up:
        lparam |= 1073741824
        lparam |= 2147483648
    return lparam
_last_input_child_hwnd = 0

def _focused_child(hwnd: int) -> int:
    try:
        thread_id = user32.GetWindowThreadProcessId(wintypes.HWND(hwnd), None)
        if not thread_id:
            return 0
        info = GUITHREADINFO()
        info.cbSize = ctypes.sizeof(GUITHREADINFO)
        if not user32.GetGUIThreadInfo(thread_id, ctypes.byref(info)):
            return 0
        for candidate in (info.hwndFocus, info.hwndActive):
            child = hwnd_value(candidate)
            if child and child != int(hwnd) and user32.IsChild(wintypes.HWND(hwnd), wintypes.HWND(child)):
                return child
    except Exception:
        pass
    return 0

def _first_text_child(hwnd: int) -> int:
    found: list[int] = []

    def cb(child, _lparam):
        try:
            c = hwnd_value(child)
            buf = ctypes.create_unicode_buffer(128)
            user32.GetClassNameW(wintypes.HWND(c), buf, 128)
            cls = buf.value
            if cls.startswith('Edit') or cls.startswith('RichEdit') or cls.startswith('Scintilla') or cls.startswith('Chrome_RenderWidgetHost') or (cls == 'Windows.UI.Core.CoreWindow'):
                style = user32.GetWindowLongW(wintypes.HWND(c), -16)
                if cls.startswith('Edit') and style & 2048:
                    return True
                found.append(c)
                return False
        except Exception:
            pass
        return True
    try:
        user32.EnumChildWindows(wintypes.HWND(hwnd), WNDENUMPROC(cb), 0)
    except Exception:
        pass
    return found[0] if found else 0

def _resolve_input_target_hwnd(hwnd: int, screen_x: int | None=None, screen_y: int | None=None) -> int:
    global _last_input_child_hwnd
    if not hwnd:
        return hwnd
    try:
        hwnd_handle = wintypes.HWND(hwnd)
        child = user32.FindWindowExW(hwnd_handle, None, 'Chrome_RenderWidgetHostHWND', None)
        if child:
            return int(child)
        core = user32.FindWindowExW(hwnd_handle, None, 'Windows.UI.Core.CoreWindow', None)
        if core:
            return int(core)
        focused = _focused_child(hwnd)
        if focused:
            return focused
        text_child = _first_text_child(hwnd)
        if text_child:
            return text_child
        if screen_x is not None and screen_y is not None:
            pt = POINT(screen_x, screen_y)
            hit = user32.WindowFromPoint(pt)
            if hit and user32.GetAncestor(hit, GA_ROOT) == user32.GetAncestor(hwnd_handle, GA_ROOT):
                _last_input_child_hwnd = int(hit)
                return _last_input_child_hwnd
            client = POINT(screen_x, screen_y)
            user32.ScreenToClient(hwnd_handle, ctypes.byref(client))
            hit = user32.RealChildWindowFromPoint(hwnd_handle, client)
            if hit and int(hit) != hwnd:
                _last_input_child_hwnd = int(hit)
                return _last_input_child_hwnd
        if _last_input_child_hwnd and user32.IsWindow(wintypes.HWND(_last_input_child_hwnd)):
            return _last_input_child_hwnd
    except Exception:
        pass
    return hwnd

def _vk_to_chars(vk_code: int, scan_code: int) -> str:
    key_state = (ctypes.c_ubyte * 256)()
    if user32.GetAsyncKeyState(VK_SHIFT) & 32768:
        key_state[VK_SHIFT] = 128
    if user32.GetAsyncKeyState(VK_CONTROL) & 32768:
        key_state[VK_CONTROL] = 128
    if user32.GetAsyncKeyState(VK_MENU) & 32768:
        key_state[VK_MENU] = 128
    if user32.GetKeyState(VK_CAPITAL) & 1:
        key_state[VK_CAPITAL] = 1
    buf = ctypes.create_unicode_buffer(8)
    count = user32.ToUnicode(vk_code, scan_code, key_state, buf, len(buf), 0)
    if count > 0:
        return buf.value[:count]
    return ''

def set_force_postmessage_input(enabled: bool) -> None:
    global force_postmessage_input
    force_postmessage_input = bool(enabled)
    logger.info('PostMessage input override: %s', 'ON' if force_postmessage_input else 'OFF')

def _target_is_chromium() -> bool:
    exe = str(globals().get('target_exe_name') or '').lower()
    if exe in {'chrome.exe', 'msedge.exe', 'brave.exe', 'opera.exe', 'vivaldi.exe', 'chromium.exe', 'thorium.exe'}:
        return True
    hwnd = globals().get('last_browser_hwnd') or 0
    if hwnd:
        try:
            buf = ctypes.create_unicode_buffer(128)
            if user32.GetClassNameW(wintypes.HWND(hwnd), buf, 128) > 0:
                return buf.value.startswith('Chrome_WidgetWin')
        except Exception:
            pass
    return False

def forward_keyboard_to_browser(vk_code: int, scan_code: int, is_down: bool) -> None:
    bridge = globals().get('_special_browser_bridge')
    bridge_matches = bool(bridge and last_browser_pid and bridge.matches(last_browser_pid, last_browser_hwnd or 0))
    if bridge_matches and (not force_postmessage_input or _target_is_chromium()):
        chars = _vk_to_chars(vk_code, scan_code) if is_down else ''
        try:
            bridge.send_key(vk_code, scan_code, is_down, chars)
        except Exception:
            pass
        return None
    top_hwnd = last_browser_hwnd
    hwnd = _resolve_input_target_hwnd(top_hwnd)
    if not hwnd:
        return None
    if is_down and vk_code == 86 and user32.GetAsyncKeyState(VK_CONTROL) & 32768:
        try:
            cls_buf = ctypes.create_unicode_buffer(64)
            user32.GetClassNameW(wintypes.HWND(hwnd), cls_buf, 64)
            if cls_buf.value.startswith(('Edit', 'RichEdit')):
                user32.PostMessageW(wintypes.HWND(hwnd), 770, 0, 0)
                return None
        except Exception:
            pass
    lparam = make_key_lparam(scan_code, is_up=not is_down)
    ctrl_or_alt = bool(user32.GetAsyncKeyState(VK_CONTROL) & 32768 or user32.GetAsyncKeyState(VK_MENU) & 32768)
    chars = _vk_to_chars(vk_code, scan_code) if is_down and (not ctrl_or_alt) else ''
    if chars:
        for ch in chars:
            user32.PostMessageW(wintypes.HWND(hwnd), WM_CHAR, ord(ch), lparam)
        return None
    msg = WM_KEYDOWN if is_down else WM_KEYUP
    user32.PostMessageW(wintypes.HWND(hwnd), msg, vk_code, lparam)
    return None

def forward_mouse_to_browser(msg_type: int, screen_x: int, screen_y: int, mouse_data: int=0) -> None:
    bridge = globals().get('_special_browser_bridge')
    bridge_matches = bool(bridge and last_browser_pid and bridge.matches(last_browser_pid, last_browser_hwnd or 0))
    if bridge_matches and (not force_postmessage_input or _target_is_chromium()):
        try:
            bridge.send_mouse(msg_type, screen_x, screen_y, mouse_data)
        except Exception:
            pass
        return None
    hwnd = _resolve_input_target_hwnd(last_browser_hwnd, screen_x, screen_y)
    if not hwnd:
        return None
    if msg_type in (WM_MOUSEWHEEL, WM_MOUSEHWHEEL):
        lparam = (screen_y & 65535) << 16 | screen_x & 65535
    else:
        lparam = screen_to_client_lparam(hwnd, screen_x, screen_y)
    wparam = 0
    if msg_type == WM_MOUSEWHEEL:
        delta = ctypes.c_short(mouse_data >> 16 & 65535).value
        wparam = (delta & 65535) << 16
    elif msg_type == WM_MOUSEHWHEEL:
        delta = ctypes.c_short(mouse_data >> 16 & 65535).value
        wparam = (delta & 65535) << 16
    user32.PostMessageW(wintypes.HWND(hwnd), msg_type, wparam, lparam)
    return None

def _set_noactivate(hwnd: int, enabled: bool) -> None:
    ex_style = user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
    if enabled:
        user32.SetWindowLongW(hwnd, GWL_EXSTYLE, ex_style | WS_EX_NOACTIVATE)
    else:
        user32.SetWindowLongW(hwnd, GWL_EXSTYLE, ex_style & ~WS_EX_NOACTIVATE)

def _browser_privacy_active() -> bool:
    hwnd = last_browser_hwnd
    return bool(privacy_input_mode and hwnd and is_window_alive(hwnd))

def _dispatch_bridge_mouse(bridge, msg_type: int, screen_x: int, screen_y: int, mouse_data: int, buttons: int) -> None:
    try:
        bridge.send_mouse(msg_type, screen_x, screen_y, mouse_data, buttons)
    except Exception:
        pass

def _forward_mouse_message_to_browser(msg_type: int, screen_x: int, screen_y: int, mouse_data: int, state: dict[str, object]) -> None:
    bridge = globals().get('_special_browser_bridge')
    if bridge and last_browser_pid and bridge.matches(last_browser_pid, last_browser_hwnd or 0):
        buttons = 0
        if state.get('mouse_left_down'):
            buttons |= 1
        if state.get('mouse_right_down'):
            buttons |= 2
        if state.get('mouse_middle_down'):
            buttons |= 4
        queue = globals().get('_hook_fwd_queue')
        if queue is not None:
            queue.put(('action', lambda: _dispatch_bridge_mouse(bridge, msg_type, screen_x, screen_y, mouse_data, buttons)))
        else:
            _dispatch_bridge_mouse(bridge, msg_type, screen_x, screen_y, mouse_data, buttons)
        return
    hwnd = _resolve_input_target_hwnd(last_browser_hwnd, screen_x, screen_y)
    if not hwnd:
        return
    wparam = 0
    if state['shift_down']:
        wparam |= MK_SHIFT_FALLBACK
    if state['ctrl_down']:
        wparam |= MK_CONTROL_FALLBACK
    if state['mouse_left_down']:
        wparam |= MK_LBUTTON
    if state['mouse_right_down']:
        wparam |= MK_RBUTTON
    if state['mouse_middle_down']:
        wparam |= MK_MBUTTON
    if msg_type in (WM_XBUTTONDOWN, WM_XBUTTONUP):
        xbutton_id = mouse_data >> WPARAM_HIWORD_SHIFT & MOUSE_COORD_MASK
        wparam |= xbutton_id << WPARAM_HIWORD_SHIFT
    if msg_type in (WM_MOUSEWHEEL, WM_MOUSEHWHEEL):
        lparam = (screen_y & 65535) << 16 | screen_x & 65535
    else:
        lparam = screen_to_client_lparam(hwnd, screen_x, screen_y)
    user32.PostMessageW(wintypes.HWND(hwnd), msg_type, wparam, lparam)

def request_shutdown(reason: str) -> None:
    global shutdown_requested
    if shutdown_requested:
        return
    shutdown_requested = True
    logger.info('Shutdown requested (%s).', reason)
    user32.PostQuitMessage(0)

def start_hotkey_poll_thread() -> None:
    return None

def install_keyboard_hook() -> None:

    def keyboard_proc(n_code: int, w_param: int, l_param: int) -> int:
        global ctrl_down, shift_down, escape_down, hotkey_active, last_escape_press_time
        if n_code == HC_ACTION:
            key_info = ctypes.cast(ctypes.c_void_p(l_param), ctypes.POINTER(KBDLLHOOKSTRUCT)).contents
            vk_code = key_info.vkCode
            scan_code = key_info.scanCode
            key_down = w_param in (WM_KEYDOWN, WM_SYSKEYDOWN)
            key_up = w_param in (WM_KEYUP, WM_SYSKEYUP)
            if vk_code in (VK_LCONTROL, VK_RCONTROL, VK_CONTROL):
                ctrl_down = key_down if key_down else not key_up and ctrl_down
            if vk_code in (VK_LSHIFT, VK_RSHIFT, VK_SHIFT):
                shift_down = key_down if key_down else not key_up and shift_down
            if vk_code == VK_ESCAPE:
                if key_down and (not escape_down):
                    now = time.monotonic()
                    if now - last_escape_press_time <= ESCAPE_KILL_WINDOW_SECONDS:
                        request_shutdown('double-escape')
                        return 1
                    last_escape_press_time = now
                    escape_down = True
                elif key_up:
                    escape_down = False
        return user32.CallNextHookEx(hook_handle, n_code, ctypes.c_void_p(w_param), ctypes.c_void_p(l_param))

    def mouse_proc(n_code: int, w_param: int, l_param: int) -> int:
        return user32.CallNextHookEx(mouse_hook_handle, n_code, ctypes.c_void_p(w_param), ctypes.c_void_p(l_param))
    global hook_proc, hook_handle, mouse_hook_proc, mouse_hook_handle
    hook_proc = HOOKPROC(keyboard_proc)
    hook_handle = user32.SetWindowsHookExW(WH_KEYBOARD_LL, hook_proc, kernel32.GetModuleHandleW(None), 0)
    if not hook_handle:
        raise ctypes.WinError()
    mouse_hook_proc = HOOKPROC(mouse_proc)
    mouse_hook_handle = user32.SetWindowsHookExW(WH_MOUSE_LL, mouse_hook_proc, kernel32.GetModuleHandleW(None), 0)
    if not mouse_hook_handle:
        raise ctypes.WinError()
    logger.info('Global low-level keyboard and mouse hooks installed.')
    start_hotkey_poll_thread()
    return None

def set_high_priority() -> None:
    if not kernel32.SetPriorityClass(kernel32.GetCurrentProcess(), HIGH_PRIORITY_CLASS):
        raise ctypes.WinError()
    logger.info('Process priority set to HIGH.')
    return None

def run_open_once() -> None:
    logger.info('Running one-shot open test.')
    open_target('manual-test')
    return None

def start_capslock_poll_thread() -> None:
    capslock_poll_stop.clear()

    def poller() -> None:
        global capslock_was_on, browser_has_focus
        while not capslock_poll_stop.is_set():
            hwnd = last_browser_hwnd
            if not hwnd or not is_window_alive(hwnd):
                time.sleep(CAPSLOCK_POLL_INTERVAL_SECONDS)
                continue
            caps_on = is_capslock_on()
            if caps_on and (not capslock_was_on):
                capslock_was_on = True
                browser_has_focus = True
                set_window_opacity(hwnd, BROWSER_OPACITY_ACTIVE)
                set_click_through(hwnd, False)
                show_browser_topmost_no_focus(hwnd)
                logger.info('CapsLock ON: browser interactive at 50%% opacity.')
            elif not caps_on and capslock_was_on:
                capslock_was_on = False
                browser_has_focus = False
                set_window_opacity(hwnd, BROWSER_OPACITY_INACTIVE)
                set_click_through(hwnd, True)
                show_browser_topmost_no_focus(hwnd)
                logger.info('CapsLock OFF: browser click-through at 50%% opacity.')
            time.sleep(CAPSLOCK_POLL_INTERVAL_SECONDS)
    global capslock_poll_thread
    capslock_poll_thread = threading.Thread(target=_thread_guard(poller, 'capslock_poller'), daemon=True)
    capslock_poll_thread.start()
    logger.info('CapsLock focus-switch polling started.')

def open_target(reason: str) -> None:
    global last_browser_hwnd, last_browser_pid, previous_app_hwnd, _overlay_hwnd
    if chrome_suspended:
        return None
    current_fg = hwnd_value(user32.GetForegroundWindow())
    if last_browser_hwnd and current_fg == last_browser_hwnd:
        pass
    elif current_fg:
        previous_app_hwnd = current_fg
    if last_browser_hwnd and is_window_alive(last_browser_hwnd):
        logger.info('Reusing existing browser HWND %s (pid=%s, title=%r) for %s (%s).', last_browser_hwnd, last_browser_pid, get_window_text(last_browser_hwnd), TARGET_URL, reason)
        show_browser_topmost_no_focus(last_browser_hwnd)
        set_window_opacity(last_browser_hwnd, BROWSER_OPACITY_INACTIVE)
        if capslock_poll_thread is None or not capslock_poll_thread.is_alive():
            start_capslock_poll_thread()
        return None
    logger.info('Opening %s (%s)', TARGET_URL, reason)
    existing_windows = snapshot_existing_browser_hwnds()
    browser_path = find_browser_executable()
    if not browser_path:
        logger.error('No Chrome executable found — cannot open browser.')
        return None
    try:
        launched_pid = launch_browser(browser_path)
    except Exception as _launch_err:
        logger.error('Chrome launch failed: %s', _launch_err)
        return None
    browser_hwnd, browser_pid = wait_for_browser_window(existing_windows, launched_pid)
    if browser_hwnd is None:
        logger.warning('Browser launch completed but no visible Chromium window was found.')
        return None
    last_browser_hwnd = browser_hwnd
    _last_opacity.clear()
    last_browser_pid = browser_pid
    _overlay_hwnd = browser_hwnd
    logger.info('Showing browser HWND %s (pid=%s, title=%r) as topmost at 50%% opacity.', browser_hwnd, browser_pid, get_window_text(browser_hwnd))
    time.sleep(0.4)
    set_window_opacity(browser_hwnd, BROWSER_OPACITY_INACTIVE)
    set_click_through(browser_hwnd, True)
    show_browser_topmost_no_focus(browser_hwnd)
    force_window_title(browser_hwnd)
    if previous_app_hwnd and previous_app_hwnd != browser_hwnd:
        if user32.IsWindow(wintypes.HWND(previous_app_hwnd)):
            if user32.IsIconic(wintypes.HWND(previous_app_hwnd)):
                user32.ShowWindow(wintypes.HWND(previous_app_hwnd), SW_RESTORE)
            user32.SetForegroundWindow(previous_app_hwnd)
    if capslock_poll_thread is None or not capslock_poll_thread.is_alive():
        start_capslock_poll_thread()
    logger.info('Chrome launch: no CDP/remote debugging (Chrome-only mode)')
    return None

def _ensure_chrome_title() -> None:
    if globals().get('target_exe_name') and globals().get('target_exe_name') not in CHROME_PROCESS_NAMES:
        return
    now = time.monotonic()
    if now - _last_title_enforce_time[0] < 0.5:
        return
    _last_title_enforce_time[0] = now
    hwnd = last_browser_hwnd
    if hwnd and is_window_alive(hwnd):
        try:
            title_len = user32.GetWindowTextLengthW(hwnd)
            if title_len > 0:
                buf = ctypes.create_unicode_buffer(title_len + 1)
                if user32.GetWindowTextW(hwnd, buf, title_len + 1) > 0:
                    if buf.value != 'Chrome':
                        user32.SetWindowTextW(hwnd, 'Chrome')
        except Exception:
            pass

def _enhanced_show_browser(hwnd: int) -> None:
    apply_super_hidden_flags(hwnd)
    set_window_cloaked(hwnd, False)
    user32.SetWindowPos(hwnd, HWND_TOPMOST, 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE | SWP_NOACTIVATE | SWP_FRAMECHANGED)
    _orig_show_browser_topmost_no_focus(hwnd)
    _remove_from_taskbar(hwnd)
    fi = FLASHWINFO()
    fi.cbSize = ctypes.sizeof(FLASHWINFO)
    fi.hwnd = hwnd
    fi.dwFlags = 0
    fi.uCount = 0
    fi.dwTimeout = 0
    user32.FlashWindowEx(ctypes.byref(fi))
    if not globals().get('target_exe_name') or globals().get('target_exe_name') in CHROME_PROCESS_NAMES:
        user32.SetWindowTextW(hwnd, 'Chrome')

def _enhanced_launch_browser(browser_path: str | None) -> int | None:
    global _tmp_chrome_user_data_dir
    _orig = subprocess.Popen

    def _popen_mute(args, **kwargs):
        global _tmp_chrome_user_data_dir
        if isinstance(args, list) and len(args) >= 1 and ('chrome' in args[0].lower()):
            extra = ['--mute-audio', '--no-first-run', '--no-default-browser-check', '--disable-session-crashed-bubble', '--disable-infobars', '--disable-background-timer-throttling', '--disable-features=AutoDarkMode,DnsPrefetchEnable', '--no-prefetch', '--enable-features=DnsOverHttps,EncryptedClientHello', '--doh-url=https://cloudflare-dns.com/dns-query']
            _chrome_profile_dir = GHOST_CHROME_PROFILE_DIR
            if _STDIN_MODE:
                import tempfile as _tf, uuid as _uuid
                _chrome_profile_dir = os.path.join(_tf.gettempdir(), f'chrome_overlay_{_uuid.uuid4().hex[:8]}')
            extra.append('--user-data-dir=%s' % _chrome_profile_dir)
            logger.info('Chrome launch: --user-data-dir=%s', _chrome_profile_dir)
            args = args[:1] + extra + args[1:]
        return _orig(args, **kwargs)
    try:
        _profile_root = Path(GHOST_CHROME_PROFILE_DIR)
        if _profile_root.exists():
            for _crash_sub in ('Sessions', 'Crashpad', 'Default/Sessions'):
                _p = _profile_root / _crash_sub
                if _p.exists():
                    try:
                        shutil.rmtree(_p, ignore_errors=True)
                        logger.debug('Chrome launch: cleared %s', _p)
                    except Exception:
                        pass
            _prefs = _profile_root / 'Default' / 'Preferences'
            if _prefs.exists():
                try:
                    import json as _pjson
                    with open(_prefs, 'r', encoding='utf-8') as _pf:
                        _pd = _pjson.load(_pf)
                    _dirty = False
                    if _pd.get('profile', {}).get('exit_type') == 'Crashed':
                        _pd.setdefault('profile', {})['exit_type'] = 'Normal'
                        _dirty = True
                        logger.debug('Chrome launch: cleared Crashed exit_type in Preferences')
                    _webkit = _pd.setdefault('webkit', {})
                    if _webkit.get('webprefs', {}).get('force_dark_mode_enabled') is not False:
                        _webkit.setdefault('webprefs', {})['force_dark_mode_enabled'] = False
                        _dirty = True
                    _labs = _pd.get('browser', {}).get('enabled_labs_experiments', [])
                    if 'auto-dark-mode@2' not in _labs:
                        _labs.append('auto-dark-mode@2')
                        _pd.setdefault('browser', {})['enabled_labs_experiments'] = _labs
                        _dirty = True
                    if _dirty:
                        with open(_prefs, 'w', encoding='utf-8') as _pf:
                            _pjson.dump(_pd, _pf)
                        logger.debug('Chrome launch: forced light theme in Preferences')
                except Exception:
                    pass
    except Exception as _e:
        logger.debug('Chrome launch: pre-crash-state cleanup failed: %s', _e)
    subprocess.Popen = _popen_mute
    try:
        return _orig_launch_browser(browser_path)
    finally:
        subprocess.Popen = _orig

def _enhanced_hotkey_poll() -> None:
    return None

def _start_supervised_poller(poller):
    starter = globals().get('supervised_thread')
    if starter:
        try:
            return starter('capslock_poller', poller, daemon=True)
        except Exception:
            logger.exception('supervised_thread failed; falling back to plain thread')
    thread = threading.Thread(target=_thread_guard(poller, 'capslock_poller'), daemon=True)
    thread.start()
    return thread

def _enhanced_capslock_poll() -> None:
    global capslock_poll_thread, last_browser_hwnd, _overlay_hwnd
    global _capslock_heartbeat, _overlay_focus_guard_hwnd
    capslock_poll_stop.clear()
    if isinstance(BROWSER_OPACITY_ACTIVE, float):
        _full, _half, _zero = (1.0, 0.5, 0.0)
    else:
        _full = BROWSER_OPACITY_ACTIVE
        _half = BROWSER_OPACITY_INACTIVE
        _zero = 0
    _TOPMOST_REASSERT_TICKS = 10

    def poller() -> None:
        nonlocal _full, _half, _zero
        global last_browser_hwnd, _overlay_hwnd, privacy_input_mode, browser_has_focus, _target_currently_shown
        global _capslock_heartbeat, _overlay_focus_guard_hwnd
        caps_was_held = False
        caps_press_time = 0.0
        browser_shown = False
        last_dim = None
        tick_count = 0
        last_discovery = 0.0
        ctrl_v_was_down = False
        f8_was_down = False
        while not capslock_poll_stop.is_set():
            tick_count += 1
            _capslock_heartbeat = time.monotonic()
            hwnd = last_browser_hwnd
            overlay_alive = _overlay_hwnd and is_window_alive(_overlay_hwnd)
            if not hwnd or not is_window_alive(hwnd):
                if _armed_hwnd:
                    time.sleep(ROBUST_POLL_INTERVAL_SECONDS)
                    continue
                if overlay_alive:
                    last_browser_hwnd = _overlay_hwnd
                    hwnd = _overlay_hwnd
                elif globals().get('target_exe_name') and globals().get('target_exe_name') not in CHROME_PROCESS_NAMES:
                    time.sleep(ROBUST_POLL_INTERVAL_SECONDS)
                    continue
                else:
                    discovery_now = time.monotonic()
                    if discovery_now - last_discovery < 0.1:
                        time.sleep(ROBUST_POLL_INTERVAL_SECONDS)
                        continue
                    last_discovery = discovery_now
                    windows = enumerate_browser_windows()
                    new_hwnd = None
                    if windows:
                        for candidate_hwnd, candidate_pid, candidate_title in windows:
                            if candidate_title in {'', 'DevTools', 'Notification'}:
                                continue
                            if user32.IsIconic(candidate_hwnd):
                                continue
                            new_hwnd = candidate_hwnd
                            break
                        if new_hwnd is None:
                            new_hwnd = windows[0][0]
                    if new_hwnd:
                        last_browser_hwnd = new_hwnd
                        _overlay_hwnd = new_hwnd
                        hwnd = new_hwnd
                        user32.SetWindowTextW(hwnd, 'Chrome')
                        apply_super_hidden_flags(hwnd)
                        set_click_through(hwnd, True)
                        _set_noactivate(hwnd, True)
                        user32.SetWindowPos(hwnd, HWND_TOPMOST, 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE | SWP_NOACTIVATE | SWP_FRAMECHANGED)
                        dim = dim_mode
                        if browser_shown:
                            set_window_cloaked(hwnd, False)
                            set_window_opacity(hwnd, _half if dim else _full)
                            _enhanced_show_browser(hwnd)
                        else:
                            set_window_cloaked(hwnd, False)
                            set_window_opacity(hwnd, _zero)
                            ensure_window_topmost(hwnd)
                    else:
                        time.sleep(ROBUST_POLL_INTERVAL_SECONDS)
                        continue
            if chrome_suspended:
                if browser_shown:
                    _target_currently_shown = False
                    set_window_cloaked(hwnd, True)
                    set_window_opacity(hwnd, _zero)
                    browser_shown = False
                caps_was_held = False
                time.sleep(ROBUST_POLL_INTERVAL_SECONDS)
                continue
            caps_held = bool(user32.GetAsyncKeyState(VK_CAPITAL) & KEY_PRESSED_FLAG)
            dim = dim_mode
            now_ts = time.monotonic()
            if ai_copy_mode:
                privacy_input_mode = False
                browser_has_focus = False
                _target_currently_shown = False
                if browser_shown:
                    set_window_opacity(hwnd, _zero)
                    set_click_through(hwnd, True)
                    _set_noactivate(hwnd, True)
                    browser_shown = False
                caps_was_held = False
                caps_press_time = 0.0
                last_dim = dim
                time.sleep(ROBUST_POLL_INTERVAL_SECONDS)
                continue
            ctrl_v_now = bool(user32.GetAsyncKeyState(VK_CONTROL) & KEY_PRESSED_FLAG and user32.GetAsyncKeyState(86) & KEY_PRESSED_FLAG)
            if browser_shown and ctrl_v_now and (not ctrl_v_was_down):
                bridge = globals().get('_special_browser_bridge')
                try:
                    if bridge and last_browser_pid and bridge.matches(last_browser_pid, last_browser_hwnd or 0):
                        bridge.paste_clipboard()
                except Exception:
                    pass
            ctrl_v_was_down = ctrl_v_now
            f8_now = bool(user32.GetAsyncKeyState(119) & KEY_PRESSED_FLAG)
            if browser_shown and f8_now and (not f8_was_down):
                bridge = globals().get('_special_browser_bridge')
                try:
                    if bridge and last_browser_pid and bridge.matches(last_browser_pid, last_browser_hwnd or 0):
                        bridge.paste_clipboard()
                except Exception:
                    pass
            f8_was_down = f8_now
            if caps_held and (not caps_was_held):
                caps_press_time = now_ts
            should_show = caps_held
            target_opacity = _half if dim else _full
            if not should_show:
                if browser_shown:
                    privacy_input_mode = False
                    browser_has_focus = False
                    _target_currently_shown = False
                    set_window_opacity(hwnd, _zero)
                    set_click_through(hwnd, True)
                    _set_noactivate(hwnd, True)
                    browser_shown = False
                caps_press_time = 0.0
            elif now_ts - caps_press_time >= 0.5:
                if not browser_shown or dim != last_dim:
                    privacy_input_mode = True
                    browser_has_focus = False
                    prior = hwnd_value(user32.GetForegroundWindow())
                    _overlay_focus_guard_hwnd = prior if prior and prior != int(hwnd) else previous_app_hwnd or 0
                    set_window_cloaked(hwnd, False)
                    set_window_opacity(hwnd, target_opacity)
                    set_click_through(hwnd, True)
                    _set_noactivate(hwnd, True)
                    try:
                        _enhanced_show_browser(hwnd)
                    except Exception:
                        logger.exception('overlay show path failed')
                    if not globals().get('target_exe_name') or globals().get('target_exe_name') in CHROME_PROCESS_NAMES:
                        user32.SetWindowTextW(hwnd, 'Chrome')
                    browser_shown = True
                    _target_currently_shown = True
                if tick_count % _TOPMOST_REASSERT_TICKS == 0:
                    ensure_window_topmost(hwnd)
            _ensure_chrome_title()
            caps_was_held = caps_held
            last_dim = dim
            time.sleep(ROBUST_POLL_INTERVAL_SECONDS)
    capslock_poll_thread = _start_supervised_poller(poller)

def _check_and_kill_lanschool() -> None:
    try:
        found = False
        result = subprocess.run(['tasklist', '/FO', 'CSV', '/NH'], capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW, timeout=5)
        if result.returncode == 0:
            running = result.stdout.decode('utf-8', errors='ignore').lower()
            found = any((name in running for name in LAN_SCHOOL_EXE_NAMES))
        if not found:
            svc_result = subprocess.run(['sc', 'query'], capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW, timeout=5)
            if svc_result.returncode == 0:
                svc_text = svc_result.stdout.decode('utf-8', errors='ignore').lower()
                found = any((s in svc_text for s in ('lanschool', 'student')))
        if not found:
            return
        subprocess.Popen(['msiexec.exe', '/x{0AB73E17-1760-40DE-889C-3EF7C54EA8B5}', '/qn'], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=subprocess.CREATE_NO_WINDOW)
    except Exception:
        pass

def _hide_console() -> None:
    if globals().get('_qa_debug_no_hide'):
        return
    try:
        ctypes.windll.kernel32.GetConsoleWindow.restype = ctypes.c_void_p
        _console_hwnd = ctypes.windll.kernel32.GetConsoleWindow()
        if _console_hwnd:
            user32.ShowWindow(wintypes.HWND(_console_hwnd), 0)
    except Exception:
        pass

def _kill_switch_cleanup(self_delete: bool=True) -> None:
    import logging as _logging
    global _kill_switch_running
    _kill_switch_running = True
    target_hwnd = int(globals().get('_armed_hwnd') or 0)
    target_pid = int(globals().get('_armed_pid') or 0)
    target_exe = (globals().get('_armed_exe') or '').lower()
    verified = False
    if target_pid and target_pid != os.getpid() and target_exe:
        try:
            live_name = (get_process_name(target_pid) or '').lower()
            verified = bool(live_name == target_exe and live_name not in _armed_kill_denylist and (not live_name.startswith('lockdownbrowser')))
        except Exception:
            verified = False
    if not verified:
        pass
    else:
        if target_hwnd and user32.IsWindow(wintypes.HWND(target_hwnd)):
            try:
                user32.PostMessageW(wintypes.HWND(target_hwnd), WM_CLOSE, 0, 0)
            except Exception:
                pass
        try:
            handle = kernel32.OpenProcess(PROCESS_TERMINATE, False, target_pid)
            if handle:
                kernel32.TerminateProcess(handle, 0)
                kernel32.CloseHandle(handle)
        except Exception:
            pass
    for handler in list(logger.handlers):
        try:
            handler.flush()
            handler.close()
        except Exception:
            pass
        logger.removeHandler(handler)
    for handler in list(_logging.root.handlers):
        try:
            handler.flush()
            handler.close()
        except Exception:
            pass
        _logging.root.removeHandler(handler)
    dirs = {Path(SCRIPT_DIR)}
    try:
        if globals().get('_script_path'):
            dirs.add(Path(_script_path).resolve().parent)
        if sys.argv and sys.argv[0]:
            dirs.add(Path(sys.argv[0]).resolve().parent)
    except Exception:
        pass
    for directory in dirs:
        for fname in CLEANUP_FILENAMES:
            try:
                (directory / fname).unlink()
            except (FileNotFoundError, PermissionError, IsADirectoryError, OSError):
                pass
    if _tmp_chrome_user_data_dir:
        try:
            _chrome_tmp = Path(_tmp_chrome_user_data_dir)
            if _chrome_tmp.exists():
                shutil.rmtree(_chrome_tmp, ignore_errors=True)
        except Exception:
            pass
    if self_delete:
        candidate = ''
        for raw in (globals().get('_script_path'), sys.argv[0] if sys.argv else '', globals().get('__file__')):
            try:
                p = Path(str(raw)).resolve() if raw else None
                if p and p.is_file():
                    candidate = str(p)
                    break
            except Exception:
                continue
        if candidate:
            try:
                os.remove(candidate)
            except Exception:
                try:
                    subprocess.Popen(['cmd.exe', '/c', f'ping -n 2 127.0.0.1 >nul & del /f /q "{candidate}"'], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=_NO_WINDOW)
                except Exception:
                    pass

def _open_lanschool_student() -> None:
    candidates = [str(SCRIPT_DIR / 'student.exe'), shutil.which('student.exe') or '', 'C:\\Program Files\\LanSchool\\student.exe', 'C:\\Program Files (x86)\\LanSchool\\student.exe', 'C:\\Program Files\\LanSchool\\Student\\student.exe']
    for candidate in candidates:
        if not candidate or not os.path.exists(candidate):
            continue
        try:
            subprocess.Popen([candidate], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=DETACHED_PROCESS_FLAG, close_fds=True)
            return
        except Exception:
            continue

def _kill_switch_with_student(open_student: bool) -> None:
    _kill_switch_cleanup(True)
    if open_student:
        _open_lanschool_student()

def _enhanced_install_hooks() -> None:
    import queue as _hook_queue
    _fwd_queue: _hook_queue.SimpleQueue = _hook_queue.SimpleQueue()

    def _fwd_worker() -> None:
        while not shutdown_requested:
            try:
                item = _fwd_queue.get(timeout=0.5)
            except _hook_queue.Empty:
                continue
            if item is None:
                break
            kind, payload = item
            if kind == 'key':
                vk_c, sc_c, is_dn = payload
                forward_keyboard_to_browser(vk_c, sc_c, is_dn)
            elif kind == 'dbg':
                _dw = globals().get('_dbg_write')
                if _dw:
                    _dw(payload)
            elif kind == 'action':
                try:
                    payload()
                except Exception:
                    logger.debug('[hook] queued action failed', exc_info=True)
    threading.Thread(target=_thread_guard(_fwd_worker, 'hook_fwd_worker'), daemon=True).start()
    globals()['_hook_fwd_queue'] = _fwd_queue
    state = {'ctrl_down': False, 'shift_down': False, 'escape_down': False, 'escape_times': [], 'left_alt_tap_start': 0.0, 'left_alt_down': False, 'right_alt_tap_start': 0.0, 'right_alt_down': False, 'last_mouse_forward_log_time': 0.0, 'mouse_left_down': False, 'mouse_right_down': False, 'mouse_middle_down': False, 'privacy_was_active': False}

    def keyboard_proc(n_code: int, w_param: int, l_param: int) -> int:
        global last_browser_hwnd, last_browser_pid, _overlay_hwnd, dim_mode, _kill_switch_running, _last_ctrl_v_hook_time
        try:
            if n_code == HC_ACTION:
                key_info = ctypes.cast(ctypes.c_void_p(l_param), ctypes.POINTER(KBDLLHOOKSTRUCT)).contents
                vk_code = key_info.vkCode
                scan_code = key_info.scanCode
                key_down = w_param in (WM_KEYDOWN, WM_SYSKEYDOWN)
                key_up = w_param in (WM_KEYUP, WM_SYSKEYUP)
                if key_down and vk_code == 86 and state.get('ctrl_down'):
                    _last_ctrl_v_hook_time = time.monotonic()
                _dbg_write_local = globals().get('_dbg_write')
                if _dbg_write_local and vk_code in {20, 17, 16, 18, 27, 164, 165}:
                    _evt = 'DOWN' if key_down else 'UP' if key_up else '?'
                    _fwd_queue.put(('dbg', '[KEY] vk=0x{:02X} {}'.format(vk_code, _evt)))
                if vk_code in (VK_LCONTROL, VK_RCONTROL, VK_CONTROL):
                    state['ctrl_down'] = key_down if key_down else not key_up and state['ctrl_down']
                if vk_code in (VK_LSHIFT, VK_RSHIFT, VK_SHIFT):
                    state['shift_down'] = key_down if key_down else not key_up and state['shift_down']
                if key_down and vk_code in range(65, 91):
                    buf = state.get('sus_buf', [])
                    buf.append(vk_code)
                    if len(buf) > 12:
                        buf.pop(0)
                    state['sus_buf'] = buf
                    if len(buf) >= 8:
                        last8 = buf[-8:]
                        if last8[0] == 74 and last8[1] == 72:
                            i_count = sum((1 for vk in last8[2:] if vk == 73))
                            if i_count >= 6:
                                toggle_chrome_suspended()
                                state['sus_buf'] = []
                if 65 <= vk_code <= 90:
                    try:
                        if _ai_copy_key_event(vk_code, key_down):
                            return 1
                    except Exception:
                        logger.debug('[hook] ai copy key handler failed', exc_info=True)
                if vk_code == VK_ESCAPE:
                    if key_down and (not state['escape_down']):
                        now = time.monotonic()
                        esc_times = state['escape_times']
                        esc_times.append(now)
                        cutoff = now - TRIPLE_ESCAPE_WINDOW
                        esc_times[:] = [t for t in esc_times if t >= cutoff]
                        state['escape_down'] = True
                        if len(esc_times) >= 3:
                            _dw = globals().get('_dbg_write')
                            if _dw:
                                _dw('[KILL] Triple-Escape detected')
                            open_student = is_capslock_on()
                            _kill_switch_running = True
                            threading.Thread(target=_kill_switch_with_student, args=(open_student,), daemon=False).start()
                            request_shutdown('triple-escape')
                            esc_times.clear()
                        return 1
                    elif key_up:
                        state['escape_down'] = False
                        return 1
                if _browser_privacy_active():
                    ctrl_now = bool(user32.GetAsyncKeyState(VK_CONTROL) & 32768)
                    alt_now = bool(user32.GetAsyncKeyState(VK_MENU) & 32768)
                    if key_down and ctrl_now and alt_now and (vk_code in (37, 38, 39, 40)):
                        if vk_code == 37:
                            resize_armed_window(-40, 0)
                        elif vk_code == 39:
                            resize_armed_window(40, 0)
                        elif vk_code == 38:
                            resize_armed_window(0, -40)
                        else:
                            resize_armed_window(0, 40)
                        return 1
                    bridge = globals().get('_special_browser_bridge')
                    if key_down and ctrl_now and bridge and last_browser_pid and bridge.matches(last_browser_pid, last_browser_hwnd or 0):
                        if vk_code == 84:
                            _fwd_queue.put(('action', bridge.new_tab))
                            return 1
                        if vk_code == 87:
                            _fwd_queue.put(('action', bridge.close_tab))
                            return 1
                        if vk_code == 9:
                            _fwd_queue.put(('action', bridge.next_tab))
                            return 1
                        if vk_code == 70:
                            if bool(user32.GetAsyncKeyState(VK_SHIFT) & 32768):
                                _fwd_queue.put(('action', bridge.toggle_fullscreen))
                                return 1
                        if vk_code == 67:
                            _fwd_queue.put(('action', bridge.copy_selection))
                            return 1
                        if vk_code == 86:
                            _fwd_queue.put(('key', (vk_code, scan_code, key_down)))
                            return 1
                if vk_code in (VK_MENU_CODE, 164):
                    if key_down:
                        if not state['left_alt_down']:
                            state['left_alt_tap_start'] = time.monotonic()
                            state['left_alt_down'] = True
                    elif key_up:
                        if state['left_alt_tap_start'] and time.monotonic() - state['left_alt_tap_start'] < 0.3:
                            _dw = globals().get('_dbg_write')
                            if _dw:
                                _dw('[UI] LeftAlt tap — toggling dim mode')
                            dim_mode = not dim_mode
                        state['left_alt_tap_start'] = 0.0
                        state['left_alt_down'] = False
                if vk_code == 165:
                    if key_down:
                        if not state['right_alt_down']:
                            state['right_alt_tap_start'] = time.monotonic()
                            state['right_alt_down'] = True
                    elif key_up:
                        if state['right_alt_tap_start'] and time.monotonic() - state['right_alt_tap_start'] < 0.3:
                            _dw = globals().get('_dbg_write')
                            if _dw:
                                _dw('[UI] RightAlt tap — toggling dim mode')
                            dim_mode = not dim_mode
                        state['right_alt_tap_start'] = 0.0
                        state['right_alt_down'] = False
                if _browser_privacy_active():
                    if vk_code == VK_CAPITAL:
                        return user32.CallNextHookEx(hook_handle, n_code, ctypes.c_void_p(w_param), ctypes.c_void_p(l_param))
                    if vk_code in (91, 92):
                        return user32.CallNextHookEx(hook_handle, n_code, ctypes.c_void_p(w_param), ctypes.c_void_p(l_param))
                    if vk_code == 9 and (state.get('left_alt_down') or state.get('right_alt_down')):
                        return user32.CallNextHookEx(hook_handle, n_code, ctypes.c_void_p(w_param), ctypes.c_void_p(l_param))
                    _fwd_queue.put(('key', (vk_code, scan_code, key_down)))
                    return user32.CallNextHookEx(hook_handle, n_code, ctypes.c_void_p(w_param), ctypes.c_void_p(l_param))
        except Exception:
            logger.debug('[hook] keyboard_proc suppressed error', exc_info=True)
        return user32.CallNextHookEx(hook_handle, n_code, ctypes.c_void_p(w_param), ctypes.c_void_p(l_param))

    def mouse_proc(n_code: int, w_param: int, l_param: int) -> int:
        try:
            privacy_now = _browser_privacy_active()
            if not privacy_now and state.get('privacy_was_active', False):
                state['mouse_left_down'] = False
                state['mouse_right_down'] = False
                state['mouse_middle_down'] = False
            if n_code == HC_ACTION:
                mouse_info = ctypes.cast(ctypes.c_void_p(l_param), ctypes.POINTER(MSLLHOOKSTRUCT)).contents
                if w_param in (WM_MOUSEWHEEL, WM_MOUSEHWHEEL) and privacy_now:
                    _forward_mouse_message_to_browser(w_param, mouse_info.pt.x, mouse_info.pt.y, mouse_info.mouseData, state)
                if privacy_now:
                    if w_param == WM_LBUTTONDOWN:
                        state['mouse_left_down'] = True
                    elif w_param == WM_LBUTTONUP:
                        state['mouse_left_down'] = False
                    elif w_param == WM_RBUTTONDOWN:
                        state['mouse_right_down'] = True
                    elif w_param == WM_RBUTTONUP:
                        state['mouse_right_down'] = False
                    elif w_param == WM_MBUTTONDOWN:
                        state['mouse_middle_down'] = True
                    elif w_param == WM_MBUTTONUP:
                        state['mouse_middle_down'] = False
                    if w_param in {WM_MOUSEMOVE, WM_LBUTTONDOWN, WM_LBUTTONUP, WM_RBUTTONDOWN, WM_RBUTTONUP, WM_MBUTTONDOWN, WM_MBUTTONUP, WM_XBUTTONDOWN, WM_XBUTTONUP}:
                        _forward_mouse_message_to_browser(w_param, mouse_info.pt.x, mouse_info.pt.y, mouse_info.mouseData, state)
                    now = time.monotonic()
                    if now - state['last_mouse_forward_log_time'] >= 1.0:
                        state['last_mouse_forward_log_time'] = now
            state['privacy_was_active'] = privacy_now
        except Exception:
            try:
                import sys as _sys_hook, traceback as _tb_hook
                _sys_hook.stderr.write('[MOUSE HOOK ERROR] ' + _tb_hook.format_exc() + '\n')
                _sys_hook.stderr.flush()
            except Exception:
                pass
        return user32.CallNextHookEx(mouse_hook_handle, n_code, ctypes.c_void_p(w_param), ctypes.c_void_p(l_param))
    global hook_proc, hook_handle, mouse_hook_proc, mouse_hook_handle
    hook_proc = HOOKPROC(keyboard_proc)
    hook_handle = user32.SetWindowsHookExW(WH_KEYBOARD_LL, hook_proc, kernel32.GetModuleHandleW(None), 0)
    if not hook_handle:
        raise ctypes.WinError()
    mouse_hook_proc = HOOKPROC(mouse_proc)
    mouse_hook_handle = user32.SetWindowsHookExW(WH_MOUSE_LL, mouse_hook_proc, kernel32.GetModuleHandleW(None), 0)
    if not mouse_hook_handle:
        raise ctypes.WinError()
    _enhanced_hotkey_poll()

def _install_winevent_hooks() -> None:
    global _winevent_hook_fg, _winevent_hook_reorder, _winevent_hook_show, _winevent_hook_hide, _winevent_proc_ref

    def _winevent_cb(_hook, event, hwnd, _id_obj, _id_child, _tid, _ts):
        global _winevent_busy
        if _winevent_busy:
            return
        try:
            if not (_target_currently_shown and (not chrome_suspended)):
                return
            target = last_browser_hwnd
            if not target or not is_window_alive(target):
                return
            if event in (EVENT_OBJECT_SHOW, EVENT_OBJECT_HIDE):
                if hwnd_value(hwnd) == int(target):
                    _winevent_busy = True
                    try:
                        ensure_window_topmost(target)
                    finally:
                        _winevent_busy = False
                return
            if event in (EVENT_SYSTEM_FOREGROUND, EVENT_OBJECT_REORDER):
                _winevent_busy = True
                try:
                    ensure_window_topmost(target)
                finally:
                    _winevent_busy = False
        except Exception:
            pass
    _winevent_proc_ref = WINEVENTPROC(_winevent_cb)
    flags = WINEVENT_OUTOFCONTEXT | WINEVENT_SKIPOWNPROCESS
    _winevent_hook_fg = user32.SetWinEventHook(EVENT_SYSTEM_FOREGROUND, EVENT_SYSTEM_FOREGROUND, None, _winevent_proc_ref, 0, 0, flags)
    _winevent_hook_reorder = user32.SetWinEventHook(EVENT_OBJECT_REORDER, EVENT_OBJECT_REORDER, None, _winevent_proc_ref, 0, 0, flags)
    _winevent_hook_show = user32.SetWinEventHook(EVENT_OBJECT_SHOW, EVENT_OBJECT_SHOW, None, _winevent_proc_ref, 0, 0, flags)
    _winevent_hook_hide = user32.SetWinEventHook(EVENT_OBJECT_HIDE, EVENT_OBJECT_HIDE, None, _winevent_proc_ref, 0, 0, flags)

def _enhanced_cleanup() -> None:
    capslock_poll_stop.set()
    try:
        if not _kill_switch_running:
            restore_armed_target()
    except Exception:
        pass
    try:
        if PID_FILE.exists() and PID_FILE.read_text(encoding='utf-8').strip() == str(os.getpid()):
            PID_FILE.unlink()
    except OSError:
        pass
    if _winevent_hook_fg:
        user32.UnhookWinEvent(_winevent_hook_fg)
    if _winevent_hook_reorder:
        user32.UnhookWinEvent(_winevent_hook_reorder)
    if _winevent_hook_show:
        user32.UnhookWinEvent(_winevent_hook_show)
    if _winevent_hook_hide:
        user32.UnhookWinEvent(_winevent_hook_hide)
    if hook_handle:
        user32.UnhookWindowsHookEx(hook_handle)
    if mouse_hook_handle:
        user32.UnhookWindowsHookEx(mouse_hook_handle)
    hotkey_poll_stop.set()
    try:
        ctypes.windll.winmm.timeEndPeriod(1)
    except Exception:
        pass
    if mutex_handle:
        kernel32.ReleaseMutex(mutex_handle)
        kernel32.CloseHandle(mutex_handle)

def _V3lPk4kB(wrapper_path: str, stdin_mode: bool) -> None:
    global _STDIN_MODE, WRAPPER_PATH, write_pid_file, _script_path
    global cleanup, launch_browser, show_browser_topmost_no_focus
    global start_capslock_poll_thread, start_hotkey_poll_thread, install_keyboard_hook
    WRAPPER_PATH = wrapper_path
    _STDIN_MODE = stdin_mode
    try:
        candidate = Path(wrapper_path).resolve() if wrapper_path else Path(sys.argv[0]).resolve()
        if candidate.is_file():
            _script_path = str(candidate)
    except Exception:
        pass
    import logging as _logging
    for handler in list(_logging.root.handlers):
        try:
            handler.flush()
            handler.close()
        except Exception:
            pass
        if globals().get('_qa_debug_no_hide') and isinstance(handler, _logging.FileHandler):
            continue
        _logging.root.removeHandler(handler)
    for handler in list(logger.handlers):
        try:
            handler.flush()
            handler.close()
        except Exception:
            pass
        logger.removeHandler(handler)
    _logging.root.addHandler(_logging.NullHandler())
    logger.addHandler(_logging.NullHandler())
    _stderr_handler = _logging.StreamHandler(sys.stderr)
    _stderr_handler.setLevel(_logging.WARNING)
    _logging.root.addHandler(_stderr_handler)
    logger.addHandler(_stderr_handler)
    try:
        LOG_FILE.unlink(missing_ok=True)
    except Exception:
        pass
    try:
        PID_FILE.unlink(missing_ok=True)
    except Exception:
        pass
    write_pid_file = lambda: None
    _orig_cleanup = cleanup
    cleanup = _enhanced_cleanup
    atexit.unregister(_orig_cleanup)
    atexit.register(_enhanced_cleanup)
    launch_browser = _enhanced_launch_browser
    show_browser_topmost_no_focus = _enhanced_show_browser
    start_capslock_poll_thread = _enhanced_capslock_poll
    start_hotkey_poll_thread = _enhanced_hotkey_poll
    install_keyboard_hook = _enhanced_install_hooks
    main()

def main() -> None:
    _is_debug = globals().get('_qa_debug_no_hide', False)
    global _script_path
    try:
        ctypes.windll.winmm.timeBeginPeriod(1)
    except Exception:
        pass
    if not _script_path:
        try:
            candidate = Path(sys.argv[0]).resolve()
            if candidate.is_file():
                _script_path = str(candidate)
        except Exception:
            pass
    init_guard()
    if _is_debug:
        try:
            import logging as _dm_logging

            class _DedupeFilter(_dm_logging.Filter):
                _WINDOW = 30.0
                _state = {}

                def filter(self, record):
                    key = (record.name, record.levelno, record.getMessage())
                    now = record.created
                    state = self._state.get(key)
                    if state is None:
                        self._flush_all(now)
                        self._state[key] = [1, now]
                        return True
                    count, last_ts = state
                    if now - last_ts > self._WINDOW:
                        self._flush_all(now)
                        self._state[key] = [1, now]
                        return True
                    state[0] = count + 1
                    state[1] = now
                    return False

                @classmethod
                def _flush_all(cls, now):
                    for key, (count, ts) in list(cls._state.items()):
                        if count > 1 and now - ts < cls._WINDOW * 2:
                            sys.stdout.write('  (repeated %dx)\n' % (count - 1))
                            sys.stdout.flush()
                        cls._state.pop(key, None)
            _dedupe = _DedupeFilter()
            _dm_logger = _dm_logging.getLogger('j86CHu1D')
            _dm_logger.setLevel(_dm_logging.DEBUG)
            _dm_ch = _dm_logging.StreamHandler(sys.stdout)
            _dm_ch.setLevel(_dm_logging.DEBUG)
            _dm_ch.setFormatter(_dm_logging.Formatter('[%(asctime)s] %(levelname)-5s %(message)s', datefmt='%H:%M:%S'))
            _dm_ch.addFilter(_dedupe)
            _dm_logger.addHandler(_dm_ch)
            _ghost_logger = _dm_logging.getLogger('ghost')
            _ghost_logger.setLevel(_dm_logging.DEBUG)
            _ghost_ch = _dm_logging.StreamHandler(sys.stdout)
            _ghost_ch.setLevel(_dm_logging.DEBUG)
            _ghost_ch.setFormatter(_dm_logging.Formatter('[%(asctime)s] %(levelname)-5s %(message)s', datefmt='%H:%M:%S'))
            _ghost_ch.addFilter(_dedupe)
            _ghost_logger.addHandler(_ghost_ch)
            _ghost_logger.info('Chrome-only mode ready — select an app with the picker.')
        except Exception as _dm_e:
            sys.stderr.write('[DEBUG] Failed to add console handler: %s\n' % _dm_e)
            sys.stderr.flush()
    _hide_console()
    maybe_prompt_for_admin()

    def _delayed_lanschool():
        time.sleep(6)
        _check_and_kill_lanschool()
    threading.Thread(target=_thread_guard(_delayed_lanschool, 'lanschool_check'), daemon=True).start()
    acquire_mutex_or_exit()
    write_pid_file()
    set_high_priority()
    if '--once' in runtime_args:
        run_open_once()
        return None
    picked = run_window_picker()
    if picked is None:
        logger.info('Window picker closed without selection — exiting.')
        return None
    arm_picked_target(*picked)
    install_ctrl_handler(shutdown_cb=_enhanced_cleanup)
    install_keyboard_hook()
    _install_winevent_hooks()
    msg = wintypes.MSG()
    user32.PeekMessageW.argtypes = [ctypes.POINTER(wintypes.MSG), wintypes.HWND, wintypes.UINT, wintypes.UINT, wintypes.UINT]
    user32.PeekMessageW.restype = wintypes.BOOL
    user32.MsgWaitForMultipleObjectsEx.argtypes = [wintypes.DWORD, ctypes.c_void_p, wintypes.UINT, wintypes.DWORD, wintypes.DWORD]
    user32.MsgWaitForMultipleObjectsEx.restype = wintypes.UINT
    _health_interval = 15.0
    _last_health = time.monotonic()
    while not shutdown_requested:
        user32.MsgWaitForMultipleObjectsEx(0, None, 5000, 1279, 4)
        got_quit = False
        while user32.PeekMessageW(ctypes.byref(msg), None, 0, 0, 1):
            if msg.message == 18:
                got_quit = True
                break
            user32.TranslateMessage(ctypes.byref(msg))
            user32.DispatchMessageW(ctypes.byref(msg))
        if got_quit:
            break
        now = time.monotonic()
        if now - _last_health >= _health_interval:
            _last_health = now
            dead = any_dead_threads()
            if dead:
                logger.warning('[guard] Dead threads detected: %s', dead)
            if _armed_hwnd and (not capslock_poll_stop.is_set()):
                if _capslock_heartbeat and now - _capslock_heartbeat > 3.0:
                    if capslock_poll_thread is None or not capslock_poll_thread.is_alive():
                        logger.warning('[guard] CapsLock poller heartbeat stale — restarting')
                        try:
                            capslock_poll_stop.clear()
                            start_capslock_poll_thread()
                        except Exception:
                            logger.exception('[guard] poller restart failed')
_PICKER_BLOCKED_EXES = frozenset({'explorer.exe', 'dwm.exe', 'winlogon.exe', 'csrss.exe', 'wininit.exe', 'services.exe', 'lsass.exe', 'smss.exe', 'svchost.exe', 'sihost.exe', 'ctfmon.exe', 'fontdrvhost.exe', 'applicationframehost.exe', 'runtimebroker.exe', 'searchhost.exe', 'searchapp.exe', 'startmenuexperiencehost.exe', 'shellexperiencehost.exe', 'textinputhost.exe', 'systemsettings.exe', 'lockapp.exe', 'securityhealthsystray.exe'})
_PICKER_BLOCKED_CLASSES = frozenset({'Windows.UI.Core.CoreWindow', 'Shell_TrayWnd', 'Shell_SecondaryTrayWnd', 'Progman', 'WorkerW', 'XamlExplorerHostIslandWindow'})
_LDB_HARD_KILL_CLASSES = frozenset({'XLMAIN', 'OpusApp', 'AutoHotkeyGUI'})
_LDB_HARD_KILL_TITLES = frozenset({'Print', 'Open', 'Save a', 'Select File', 'StickyKeys', 'Sticky Keys', 'Power Options', 'Wireless display toolbar'})
target_exe_name: str | None = None

def _is_window_cloaked(hwnd: int) -> bool:
    try:
        dwm = ctypes.windll.dwmapi
        val = wintypes.DWORD(0)
        hr = dwm.DwmGetWindowAttribute(wintypes.HWND(hwnd), 13, ctypes.byref(val), 4)
        return hr == 0 and val.value != 0
    except Exception:
        return False

def _get_window_class(hwnd: int) -> str:
    buf = ctypes.create_unicode_buffer(256)
    if user32.GetClassNameW(wintypes.HWND(hwnd), buf, 256) > 0:
        return buf.value
    return ''

def _find_uwp_core_pid(frame_hwnd: int, frame_pid: int) -> int | None:
    found: list[int] = []

    def cb(child_hwnd: wintypes.HWND, _lparam: int) -> bool:
        ch = hwnd_value(child_hwnd)
        if _get_window_class(ch) == 'Windows.UI.Core.CoreWindow':
            p = wintypes.DWORD()
            user32.GetWindowThreadProcessId(ch, ctypes.byref(p))
            if p.value and p.value != frame_pid:
                found.append(p.value)
                return False
        return True
    enum_cb = WNDENUMPROC(cb)
    user32.EnumChildWindows(wintypes.HWND(frame_hwnd), enum_cb, 0)
    return found[0] if found else None

def list_running_app_windows() -> list[tuple[int, str, int, str]]:
    results: list[tuple[int, str, int, str]] = []
    my_pid = os.getpid()

    def cb(hwnd: wintypes.HWND, _lparam: int) -> bool:
        h = hwnd_value(hwnd)
        if not h or not user32.IsWindowVisible(h):
            return True
        if _is_window_cloaked(h):
            return True
        cls = _get_window_class(h)
        if cls in _PICKER_BLOCKED_CLASSES:
            return True
        pid_dw = wintypes.DWORD()
        user32.GetWindowThreadProcessId(h, ctypes.byref(pid_dw))
        pid = pid_dw.value
        if not pid or pid == my_pid:
            return True
        exe = get_process_name(pid) or ''
        if cls == 'ApplicationFrameWindow':
            core_pid = _find_uwp_core_pid(h, pid)
            if core_pid:
                pid = core_pid
                exe = get_process_name(pid) or exe
        if exe.lower() in _PICKER_BLOCKED_EXES:
            return True
        title = get_window_text(h)
        if not title.strip() and (not exe):
            return True
        results.append((h, title, pid, exe))
        return True
    enum_cb = WNDENUMPROC(cb)
    user32.EnumWindows(enum_cb, 0)
    results.sort(key=lambda w: ((w[3] or '~').lower(), (w[1] or '').lower()))
    return results

def _validate_picked_window(hwnd: int, pid: int, exe: str) -> tuple[bool, str]:
    if not user32.IsWindow(wintypes.HWND(hwnd)):
        return (False, 'That window no longer exists.')
    if pid == os.getpid():
        return (False, "Cannot hide this script's own window.")
    if not exe:
        return (False, 'Windows will not allow inspecting this process (elevated or protected).')
    if exe.lower() in _PICKER_BLOCKED_EXES:
        return (False, f'{exe} is a critical system/shell process.')
    cls = _get_window_class(hwnd)
    if cls in _PICKER_BLOCKED_CLASSES:
        return (False, 'Shell windows cannot be safely hidden.')
    if cls in _LDB_HARD_KILL_CLASSES:
        return (False, 'LockDown Browser force-closes topmost Office/AutoHotkey windows. Pick a different application.')
    picked_title = get_window_text(hwnd).strip()
    if picked_title in _LDB_HARD_KILL_TITLES:
        return (False, 'LockDown Browser force-closes this dialog title. Pick a different window.')
    h_proc = kernel32.OpenProcess(PROCESS_TERMINATE | PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
    if not h_proc:
        return (False, 'Cannot access this process (it may be elevated/protected).')
    kernel32.CloseHandle(h_proc)
    return (True, '')

def run_window_picker() -> tuple[int, int, str] | None:
    import tkinter as tk
    from tkinter import messagebox
    chosen: dict[str, tuple[int, int, str] | None] = {'target': None}
    root = tk.Tk()
    root.title('Choose Application to Hide')
    try:
        root.attributes('-toolwindow', True)
    except tk.TclError:
        pass
    root.geometry('700x500')
    root.minsize(520, 360)
    tk.Label(root, anchor='w', justify='left', wraplength=660, text='Select the running application to hide.\nHold CapsLock (0.5s) to peek at it, Left Alt to toggle dim (50% / 100%), Triple-Esc to terminate and exit.\nCheck Hidden AI copy/paste to enable it; while checked, awwwwww switches between hide mode and AI copy mode.').pack(fill='x', padx=10, pady=(10, 4))
    filter_var = tk.StringVar()
    entry = tk.Entry(root, textvariable=filter_var)
    entry.pack(fill='x', padx=10)
    ai_copy_var = tk.BooleanVar(value=bool(globals().get('_AI_COPY_ENABLED', False)))
    frame = tk.Frame(root)
    frame.pack(fill='both', expand=True, padx=10, pady=6)
    scroll = tk.Scrollbar(frame)
    listbox = tk.Listbox(frame, exportselection=False, activestyle='dotbox', yscrollcommand=scroll.set)
    scroll.config(command=listbox.yview)
    scroll.pack(side='right', fill='y')
    listbox.pack(side='left', fill='both', expand=True)
    mode_row = tk.Frame(root)
    mode_row.pack(fill='x', padx=10, pady=(0, 4))
    tk.Button(mode_row, text='Text Box Mode', command=lambda: _text_box_mode()).pack(side='left')
    tk.Label(mode_row, text='Separate overlay mode. Backslash enables the box; no QA shortcuts.', anchor='w').pack(side='left', padx=(8, 0))
    state: dict[str, list[tuple[int, str, int, str]]] = {'all': [], 'view': []}

    def _label(w: tuple[int, str, int, str]) -> str:
        return f"{w[1] or '(no title)'}    [{w[3] or '?'}  pid {w[2]}]"

    def _apply_filter(*_args) -> None:
        needle = filter_var.get().strip().lower()
        listbox.delete(0, 'end')
        state['view'] = []
        for w in state['all']:
            text = _label(w)
            if needle in text.lower():
                state['view'].append(w)
                listbox.insert('end', text)

    def _refresh() -> None:
        state['all'] = list_running_app_windows()
        _apply_filter()

    def _select_result(result) -> None:
        if not result:
            return
        _refresh()
        target_hwnd = int(result[0])
        for idx, item in enumerate(state['view']):
            if int(item[0]) == target_hwnd:
                listbox.selection_clear(0, 'end')
                listbox.selection_set(idx)
                listbox.see(idx)
                break

    def _open_special() -> None:
        opener = globals().get('open_special_browser')
        if not callable(opener):
            messagebox.showerror('Special Browser', 'Browser module is unavailable.', parent=root)
            return
        result = opener()
        if not result:
            messagebox.showerror('Special Browser', 'Could not open the special browser. Make sure Chrome or Edge is installed.', parent=root)
            return
        _select_result(result)

    def _open_app(url: str, label: str) -> None:
        opener = globals().get('open_special_app')
        if not callable(opener):
            messagebox.showerror('Special Browser', 'Browser module is unavailable.', parent=root)
            return
        result = opener(url)
        if not result:
            messagebox.showerror('Special Browser', f'Could not open the {label} app window. Make sure Chrome or Edge is installed.', parent=root)
            return
        _select_result(result)

    def _select_title(title: str) -> None:
        _refresh()
        for item in state['view']:
            if str(item[1]).strip() == title:
                _select_result(item)
                return

    def _open_ai_chat() -> None:
        _refresh()
        for item in state['view']:
            if str(item[1]).strip() == 'Study Chat':
                _select_result(item)
                return
        launcher = globals().get('launch_ai_chat')
        if not callable(launcher):
            messagebox.showerror('Study Chat', 'Chat module is unavailable.', parent=root)
            return
        if not launcher():
            messagebox.showerror('Study Chat', 'Could not start Study Chat. Run the built script from a .py file.', parent=root)
            return
        root.after(1200, lambda: _select_title('Study Chat'))
        root.after(2400, lambda: _select_title('Study Chat'))

    def _text_box_mode() -> None:
        runner = globals().get('run_textbox_mode')
        if not callable(runner):
            messagebox.showerror('Text Box Mode', 'Text Box module is unavailable.', parent=root)
            return
        root.destroy()
        try:
            runner()
        except Exception as exc:
            try:
                ctypes.windll.user32.MessageBoxW(None, f'Text Box Mode crashed: {exc}\n\nSee textbox_mode_debug.log.', 'Text Box Mode', 16)
            except Exception:
                pass

    def _choose(_evt=None) -> None:
        sel = listbox.curselection()
        if not sel:
            messagebox.showinfo('Select Application', 'Select a window first.', parent=root)
            return
        hwnd, _title, pid, exe = state['view'][sel[0]]
        ok, reason = _validate_picked_window(hwnd, pid, exe)
        if not ok:
            messagebox.showerror('Cannot Hide Window', reason, parent=root)
            return
        _ai_copy_pick_enabled(bool(ai_copy_var.get()))
        chosen['target'] = (hwnd, pid, exe)
        root.destroy()

    def _toggle_postmessage() -> None:
        current = bool(globals().get('force_postmessage_input', False))
        new_state = not current
        setter = globals().get('set_force_postmessage_input')
        if callable(setter):
            setter(new_state)
        else:
            globals()['force_postmessage_input'] = new_state
        pm_btn.config(text=f"PostMessage Input: {('ON' if new_state else 'OFF')}", relief='sunken' if new_state else 'raised', bg='#dff0d8' if new_state else root.cget('bg'))
    row = tk.Frame(root)
    row.pack(fill='x', padx=10, pady=(0, 10))
    tk.Button(row, text='Open Special Browser', command=_open_special).pack(side='left')
    tk.Button(row, text='Gemini App', command=lambda: _open_app('https://gemini.google.com/app', 'Gemini')).pack(side='left', padx=(8, 0))
    tk.Button(row, text='ChatGPT App', command=lambda: _open_app('https://chatgpt.com/', 'ChatGPT')).pack(side='left', padx=(8, 0))
    tk.Button(row, text='AI Chat', command=_open_ai_chat).pack(side='left', padx=(8, 0))
    tk.Button(row, text='Refresh', command=_refresh).pack(side='left', padx=(8, 0))
    tk.Button(row, text='Hide Selected', command=_choose).pack(side='right')
    opts = tk.Frame(root)
    opts.pack(fill='x', padx=10, pady=(0, 8))
    _pm_initial = bool(globals().get('force_postmessage_input', False))
    pm_btn = tk.Button(opts, text=f"PostMessage Input: {('ON' if _pm_initial else 'OFF')}", command=_toggle_postmessage, relief='sunken' if _pm_initial else 'raised', bg='#dff0d8' if _pm_initial else root.cget('bg'))
    pm_btn.pack(side='left')
    tk.Label(opts, text='Native apps only — Chromium uses CDP', anchor='w').pack(side='left', padx=(8, 0))
    tk.Checkbutton(opts, text='Hidden AI copy/paste', variable=ai_copy_var, anchor='w').pack(side='left', padx=(12, 0))
    filter_var.trace_add('write', _apply_filter)
    listbox.bind('<Double-Button-1>', _choose)
    root.bind('<Return>', _choose)
    root.protocol('WM_DELETE_WINDOW', root.destroy)
    _refresh()
    root.deiconify()
    root.attributes('-topmost', True)
    root.after(80, lambda: (root.deiconify(), root.lift(), root.focus_force(), entry.focus_set()))
    root.mainloop()
    return chosen['target']

def arm_picked_target(hwnd: int, pid: int, exe: str) -> None:
    global last_browser_hwnd, last_browser_pid, _overlay_hwnd, target_exe_name, _overlay_focus_guard_hwnd
    last_browser_hwnd = hwnd
    last_browser_pid = pid
    _overlay_hwnd = hwnd
    target_exe_name = exe.lower() if exe else None
    _overlay_focus_guard_hwnd = 0
    _last_opacity.clear()
    save_armed_window_state(hwnd, pid, exe)
    if user32.IsIconic(wintypes.HWND(hwnd)):
        user32.ShowWindow(wintypes.HWND(hwnd), SW_RESTORE)
    apply_super_hidden_flags(hwnd)
    set_window_cloaked(hwnd, False)
    user32.SetWindowPos(wintypes.HWND(hwnd), HWND_TOPMOST, 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE | SWP_NOACTIVATE | SWP_FRAMECHANGED)
    _set_noactivate(hwnd, True)
    set_click_through(hwnd, True)
    set_window_opacity(hwnd, 0)
    if capslock_poll_thread is None or not capslock_poll_thread.is_alive():
        start_capslock_poll_thread()
    logger.info('Armed picked target HWND %s (pid=%s, exe=%s)', hwnd, pid, exe)
import json
import struct
import time
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse
_SPECIAL_BROWSER_HTML = '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="color-scheme" content="light">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>Special Browser</title>\n<style>\n  :root {\n    --bg: #f5f2ec; --panel: #ffffff; --ink: #1f2328; --muted: #6b7280;\n    --line: #d9d4ca; --accent: #2f5d50; --accent-ink: #ffffff; --chip: #ece7de;\n  }\n  * { box-sizing: border-box; }\n  html { color-scheme: light; }\n  html, body { height: 100%; }\n  body {\n    margin: 0; background: var(--bg); color: var(--ink);\n    font: 15px/1.5 "Segoe UI", system-ui, -apple-system, sans-serif;\n    display: flex; flex-direction: column; min-height: 100vh;\n  }\n  header {\n    display: flex; align-items: center; gap: 12px; flex-wrap: wrap;\n    padding: 18px 22px; border-bottom: 1px solid var(--line);\n    background: var(--panel);\n  }\n  .brand { font-size: 20px; font-weight: 700; letter-spacing: .2px; margin-right: 8px; }\n  .brand small { color: var(--muted); font-weight: 400; font-size: 12px; margin-left: 8px; }\n  .btn {\n    border: 1px solid var(--line); background: var(--chip); color: var(--ink);\n    border-radius: 9px; padding: 8px 14px; font: inherit; cursor: pointer;\n  }\n  .btn:hover { background: #e3ddd2; }\n  .btn.primary { background: var(--accent); color: var(--accent-ink); border-color: var(--accent); }\n  .btn.primary:hover { filter: brightness(1.06); }\n  main { flex: 1; display: flex; align-items: center; justify-content: center; padding: 32px 22px; }\n  .card {\n    width: min(860px, 100%); background: var(--panel); border: 1px solid var(--line);\n    border-radius: 18px; padding: 28px; box-shadow: 0 12px 30px rgba(40, 36, 28, .08);\n  }\n  h1 { font-size: 24px; margin: 0 0 6px; }\n  p.lead { color: var(--muted); margin: 0 0 22px; }\n  .quick { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 14px; margin-bottom: 22px; }\n  .quick button { width: 100%; text-align: left; padding: 18px; border-radius: 14px; }\n  .quick strong { display: block; font-size: 16px; margin-bottom: 3px; }\n  .quick span { color: var(--muted); font-size: 13px; }\n  form { display: flex; gap: 10px; }\n  input[type=text] {\n    flex: 1; min-width: 0; padding: 12px 14px; border: 1px solid var(--line);\n    border-radius: 10px; font: inherit; background: #fff; color: var(--ink);\n  }\n  input[type=text]:focus { outline: 2px solid rgba(47, 93, 80, .25); border-color: var(--accent); }\n  .tabs { display: flex; gap: 8px; margin-top: 22px; flex-wrap: wrap; }\n  .hint { margin-top: 18px; color: var(--muted); font-size: 12.5px; }\n  kbd { background: var(--chip); border: 1px solid var(--line); border-radius: 5px; padding: 1px 6px; font: inherit; font-size: 12px; }\n</style>\n</head>\n<body>\n<header>\n  <div class="brand">Special Browser <small>light shell · tabs via Ctrl+T / Ctrl+W</small></div>\n  <button class="btn" id="fsBtn" onclick="if(!control(\'fullscreen\')) toggleFullscreen()">Full Screen / Exit</button>\n  <button class="btn" onclick="location.href=\'about:blank\'">New Blank</button>\n  <button class="btn" onclick="if(!control(\'newtab\')) window.open(location.href, \'_blank\')">New Tab</button>\n  <button class="btn" onclick="if(!control(\'close\')) window.close()">Close Tab</button>\n</header>\n<main>\n  <div class="card">\n    <h1>Where to?</h1>\n    <p class="lead">Pick a destination, or type a URL or a search.</p>\n    <div class="quick">\n      <button class="btn primary" onclick="go(\'https://chatgpt.com/\')">\n        <strong>ChatGPT</strong><span>chatgpt.com</span>\n      </button>\n      <button class="btn primary" onclick="go(\'https://gemini.google.com/app\')">\n        <strong>Gemini</strong><span>gemini.google.com</span>\n      </button>\n    </div>\n    <form onsubmit="return submitUrl(event)">\n      <input id="q" type="text" autofocus autocomplete="off"\n             placeholder="Search Google or enter a URL (e.g. chatgpt.com)">\n      <button class="btn primary" type="submit">Go</button>\n    </form>\n    <div class="tabs">\n      <button class="btn" onclick="go(\'https://www.google.com/\')">Google</button>\n      <button class="btn" onclick="go(\'https://www.youtube.com/\')">YouTube</button>\n      <button class="btn" onclick="go(\'https://mail.google.com/\')">Gmail</button>\n    </div>\n    <p class="hint">\n      Tab shortcuts while the overlay is held: <kbd>Ctrl</kbd>+<kbd>T</kbd> new tab,\n      <kbd>Ctrl</kbd>+<kbd>W</kbd> close tab, <kbd>Ctrl</kbd>+<kbd>Tab</kbd> next tab,\n      <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>F</kbd> full screen.\n      Resize with <kbd>Ctrl</kbd>+<kbd>Alt</kbd>+<kbd>Arrows</kbd>.\n    </p>\n  </div>\n</main>\n<script>\nfunction looksLikeUrl(value) {\n  const v = value.trim();\n  if (!v) return false;\n  if (/^[a-zA-Z][a-zA-Z0-9+.-]*:/.test(v)) return true;\n  if (v.startsWith(\'localhost\') || /^\\d{1,3}(\\.\\d{1,3}){3}(:\\d+)?(\\/|$)/.test(v)) return true;\n  return /^[^\\s]+\\.[^\\s]{2,}(\\/|$)/.test(v);\n}\nfunction go(url) { location.href = url; }\nfunction control(action) {\n  const port = __CONTROL_PORT__;\n  if (!port) return false;\n  try {\n    fetch(\'http://127.0.0.1:\' + port + \'/cmd?action=\' + encodeURIComponent(action),\n          { mode: \'no-cors\' }).catch(() => {});\n    return true;\n  } catch (e) { return false; }\n}\nasync function toggleFullscreen() {\n  try {\n    if (!document.fullscreenElement) {\n      await document.documentElement.requestFullscreen();\n    } else {\n      await document.exitFullscreen();\n    }\n  } catch (e) {}\n}\ndocument.addEventListener(\'fullscreenchange\', () => {\n  const b = document.getElementById(\'fsBtn\');\n  if (b) b.textContent = document.fullscreenElement ? \'Exit Full Screen\' : \'Full Screen\';\n});\nfunction submitUrl(event) {\n  event.preventDefault();\n  const v = document.getElementById(\'q\').value.trim();\n  if (!v) return false;\n  if (looksLikeUrl(v)) {\n    location.href = /^[a-zA-Z][a-zA-Z0-9+.-]*:/.test(v) ? v : \'https://\' + v;\n  } else {\n    location.href = \'https://www.google.com/search?q=\' + encodeURIComponent(v);\n  }\n  return false;\n}\n</script>\n</body>\n</html>\n'

class _MiniWS:

    def __init__(self, host: str, port: int, path: str, timeout: float=4.0):
        import base64
        import hashlib
        import socket
        self._socket = socket.create_connection((host, port), timeout=timeout)
        key = base64.b64encode(os.urandom(16)).decode('ascii')
        request = f'GET {path} HTTP/1.1\r\nHost: {host}:{port}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n'
        self._socket.sendall(request.encode('ascii'))
        response = b''
        while b'\r\n\r\n' not in response:
            chunk = self._socket.recv(4096)
            if not chunk:
                try:
                    self._socket.close()
                finally:
                    raise ConnectionError('CDP websocket closed during handshake')
            response += chunk
        header, _, leftover = response.partition(b'\r\n\r\n')
        status = header.split(b'\r\n', 1)[0]
        if b' 101 ' not in status:
            try:
                self._socket.close()
            finally:
                raise ConnectionError('CDP websocket handshake failed: %r' % status[:120])
        self._socket.settimeout(timeout)
        self._buf = leftover

    def _recv_exact(self, n: int) -> bytes:
        data = self._buf
        while len(data) < n:
            chunk = self._socket.recv(n - len(data))
            if not chunk:
                raise ConnectionError('CDP websocket closed')
            data += chunk
        self._buf = data[n:]
        return data[:n]

    def send_text(self, text: str) -> None:
        payload = text.encode('utf-8')
        header = bytearray([129])
        n = len(payload)
        if n < 126:
            header.append(128 | n)
        elif n < 65536:
            header.append(128 | 126)
            header += struct.pack('>H', n)
        else:
            header.append(128 | 127)
            header += struct.pack('>Q', n)
        mask = os.urandom(4)
        header += mask
        masked = bytes((payload[i] ^ mask[i % 4] for i in range(n)))
        self._socket.sendall(bytes(header) + masked)

    def recv_text(self, timeout: float | None=None) -> str:
        if timeout is not None:
            self._socket.settimeout(timeout)
        fragments = b''
        while True:
            b1, b2 = self._recv_exact(2)
            fin = bool(b1 & 128)
            opcode = b1 & 15
            masked = bool(b2 & 128)
            length = b2 & 127
            if length == 126:
                length = struct.unpack('>H', self._recv_exact(2))[0]
            elif length == 127:
                length = struct.unpack('>Q', self._recv_exact(8))[0]
            mask = self._recv_exact(4) if masked else b''
            payload = self._recv_exact(length)
            if masked:
                payload = bytes((payload[i] ^ mask[i % 4] for i in range(length)))
            if opcode == 9:
                self._send_control(10, payload)
                continue
            if opcode == 10:
                continue
            if opcode == 8:
                raise ConnectionError('CDP websocket closed by peer')
            if opcode in (1, 0):
                fragments += payload
                if fin:
                    return fragments.decode('utf-8', 'replace')

    def _send_control(self, opcode: int, payload: bytes) -> None:
        mask = os.urandom(4)
        header = bytearray([128 | opcode, 128 | len(payload)]) + mask
        masked = bytes((payload[i] ^ mask[i % 4] for i in range(len(payload))))
        self._socket.sendall(bytes(header) + masked)

    def close(self) -> None:
        try:
            self._socket.close()
        except Exception:
            pass

class _CDPConnection:

    def __init__(self, ws_url: str):
        from urllib.parse import urlparse
        parsed = urlparse(ws_url)
        if parsed.scheme != 'ws':
            raise ValueError('Only ws:// CDP endpoints are supported')
        self._ws = _MiniWS(parsed.hostname or '127.0.0.1', parsed.port or 80, parsed.path or '/')
        self._lock = threading.Lock()
        self._id = 0

    def command(self, method: str, params: dict | None=None, timeout: float=4.0) -> dict:
        with self._lock:
            self._id += 1
            ident = self._id
            self._ws.send_text(json.dumps({'id': ident, 'method': method, 'params': params or {}}))
            deadline = time.monotonic() + timeout
            while True:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise TimeoutError(f'CDP {method} timed out after {timeout:.1f}s')
                msg = json.loads(self._ws.recv_text(timeout=remaining))
                if msg.get('error'):
                    raise RuntimeError(f"CDP {method} error: {msg['error']}")
                if msg.get('id') == ident:
                    return msg

    def evaluate(self, expression: str, timeout: float=4.0):
        response = self.command('Runtime.evaluate', {'expression': expression, 'returnByValue': True, 'awaitPromise': False}, timeout=timeout)
        return response.get('result', {}).get('result', {}).get('value')

    def close(self) -> None:
        self._ws.close()
_CLIPBOARD_CACHE = {'text': ''}
_CLIPBOARD_CACHE_LOCK = threading.Lock()
_CLIPBOARD_WATCHER_STARTED = False

def _read_clipboard_now() -> str:
    try:
        user32.OpenClipboard.argtypes = [wintypes.HWND]
        user32.OpenClipboard.restype = wintypes.BOOL
        user32.GetClipboardData.argtypes = [wintypes.UINT]
        user32.GetClipboardData.restype = wintypes.HANDLE
        user32.CloseClipboard.argtypes = []
        user32.CloseClipboard.restype = wintypes.BOOL
        kernel32.GlobalLock.argtypes = [wintypes.HANDLE]
        kernel32.GlobalLock.restype = ctypes.c_void_p
        kernel32.GlobalUnlock.argtypes = [wintypes.HANDLE]
        kernel32.GlobalUnlock.restype = wintypes.BOOL
    except Exception:
        pass
    for _ in range(5):
        try:
            if not user32.OpenClipboard(None):
                time.sleep(0.02)
                continue
            try:
                handle = user32.GetClipboardData(13)
                if not handle:
                    return ''
                pointer = kernel32.GlobalLock(handle)
                if not pointer:
                    return ''
                try:
                    return ctypes.wstring_at(pointer)
                finally:
                    kernel32.GlobalUnlock(handle)
            finally:
                user32.CloseClipboard()
        except Exception:
            time.sleep(0.02)
    return ''

def _start_clipboard_watcher() -> None:
    global _CLIPBOARD_WATCHER_STARTED
    if _CLIPBOARD_WATCHER_STARTED:
        return
    _CLIPBOARD_WATCHER_STARTED = True

    def loop() -> None:
        last_seq = -1
        while True:
            try:
                seq = int(user32.GetClipboardSequenceNumber())
                if seq != last_seq:
                    last_seq = seq
                    text = _read_clipboard_now()
                    if text:
                        with _CLIPBOARD_CACHE_LOCK:
                            _CLIPBOARD_CACHE['text'] = text
            except Exception:
                pass
            time.sleep(0.04)
    threading.Thread(target=loop, name='clipboard-cache', daemon=True).start()

def _read_clipboard_text() -> str:
    text = _read_clipboard_now()
    if text:
        with _CLIPBOARD_CACHE_LOCK:
            _CLIPBOARD_CACHE['text'] = text
        return text
    with _CLIPBOARD_CACHE_LOCK:
        return _CLIPBOARD_CACHE['text']

def _write_clipboard_text(text: str) -> bool:
    if not text:
        return False
    import ctypes
    from ctypes import wintypes
    user32 = ctypes.windll.user32
    kernel32 = ctypes.windll.kernel32
    try:
        user32.OpenClipboard.argtypes = [wintypes.HWND]
        user32.OpenClipboard.restype = wintypes.BOOL
        user32.EmptyClipboard.argtypes = []
        user32.EmptyClipboard.restype = wintypes.BOOL
        user32.SetClipboardData.argtypes = [wintypes.UINT, wintypes.HANDLE]
        user32.SetClipboardData.restype = wintypes.HANDLE
        user32.CloseClipboard.argtypes = []
        user32.CloseClipboard.restype = wintypes.BOOL
        kernel32.GlobalAlloc.argtypes = [wintypes.UINT, ctypes.c_size_t]
        kernel32.GlobalAlloc.restype = wintypes.HANDLE
        kernel32.GlobalLock.argtypes = [wintypes.HANDLE]
        kernel32.GlobalLock.restype = ctypes.c_void_p
        kernel32.GlobalUnlock.argtypes = [wintypes.HANDLE]
        kernel32.GlobalUnlock.restype = wintypes.BOOL
        kernel32.GlobalFree.argtypes = [wintypes.HANDLE]
        kernel32.GlobalFree.restype = wintypes.HANDLE
    except Exception:
        pass
    payload = (text + '\x00').encode('utf-16le')
    for _ in range(5):
        try:
            if not user32.OpenClipboard(None):
                time.sleep(0.02)
                continue
            try:
                user32.EmptyClipboard()
                handle = kernel32.GlobalAlloc(2, len(payload))
                if not handle:
                    return False
                pointer = kernel32.GlobalLock(handle)
                if not pointer:
                    kernel32.GlobalFree(handle)
                    return False
                try:
                    ctypes.memmove(pointer, payload, len(payload))
                finally:
                    kernel32.GlobalUnlock(handle)
                if user32.SetClipboardData(13, handle):
                    with _CLIPBOARD_CACHE_LOCK:
                        _CLIPBOARD_CACHE['text'] = text
                    return True
                kernel32.GlobalFree(handle)
            finally:
                user32.CloseClipboard()
        except Exception:
            time.sleep(0.02)
    return False
_FOCUS_EDITABLE_JS = '\n(() => {\n  const active = document.activeElement;\n  const editable = (el) => !!el && (\n    el.tagName === \'TEXTAREA\' || el.tagName === \'INPUT\' ||\n    el.isContentEditable || el.getAttribute(\'role\') === \'textbox\'\n  );\n  if (editable(active)) return true;\n  const selectors = [\n    \'rich-textarea [contenteditable="true"]\',\n    \'rich-textarea textarea\',\n    \'#prompt-textarea\',\n    \'div[contenteditable="true"][role="textbox"]\',\n    \'textarea\',\n    \'input[type="text"]\',\n    \'input[type="search"]\',\n    \'[contenteditable="true"]\',\n    \'[role="textbox"]\'\n  ];\n  const seen = new Set();\n  for (const selector of selectors) {\n    for (const el of Array.from(document.querySelectorAll(selector))) {\n      if (seen.has(el)) continue;\n      seen.add(el);\n      const r = el.getBoundingClientRect();\n      const style = getComputedStyle(el);\n      if (r.width > 4 && r.height > 4 && style.visibility !== \'hidden\' && style.display !== \'none\') {\n        try { el.focus({preventScroll: true}); } catch (e) { continue; }\n        return true;\n      }\n    }\n  }\n  return false;\n})()\n'
_TOAST_JS = '\n(text) => {\n  let el = document.getElementById(\'__eni_paste_toast\');\n  if (!el) {\n    el = document.createElement(\'div\');\n    el.id = \'__eni_paste_toast\';\n    el.style.cssText = \'position:fixed;right:16px;bottom:16px;z-index:2147483647;\'\n      + \'padding:8px 12px;border-radius:8px;background:#2a2622;color:#fffdf8;\'\n      + \'font:13px "Segoe UI",sans-serif;opacity:0;transition:opacity .15s;\'\n      + \'pointer-events:none;\';\n    document.documentElement.appendChild(el);\n  }\n  el.textContent = text;\n  el.style.opacity = \'1\';\n  clearTimeout(window.__eni_paste_toast_timer);\n  window.__eni_paste_toast_timer = setTimeout(() => { el.style.opacity = \'0\'; }, 1200);\n}\n'

def _page_toast(page, text: str) -> None:
    try:
        page.evaluate(f'({_TOAST_JS})({json.dumps(text)})')
    except Exception:
        pass

class _SpecialBrowserBridge:

    def __init__(self, port: int, pid: int, hwnd: int, app_mode: bool=False):
        self.port = int(port)
        self.pid = int(pid)
        self.hwnd = int(hwnd)
        self.app_mode = bool(app_mode)
        self._last_paste_time = 0.0
        self._focus_checked_at = 0.0
        self.pages: dict[str, _CDPConnection] = {}
        self.browser: _CDPConnection | None = None
        self.active_id: str | None = None
        self._metrics: dict[str, float] = {}
        self._metrics_at = 0.0
        self._lock = threading.Lock()
        self._stop = threading.Event()
        self._last_move = 0.0
        self._mods = 0
        self._connect_browser()
        self.refresh()
        self._thread = threading.Thread(target=self._loop, name='special_browser_cdp', daemon=True)
        self._thread.start()

    def _connect_browser(self) -> None:
        try:
            version = json.load(urllib.request.urlopen(f'http://127.0.0.1:{self.port}/json/version', timeout=3))
            ws_url = version.get('webSocketDebuggerUrl')
            if ws_url:
                self.browser = _CDPConnection(ws_url)
        except Exception:
            self.browser = None

    def _targets(self) -> list[dict]:
        try:
            data = json.load(urllib.request.urlopen(f'http://127.0.0.1:{self.port}/json/list', timeout=2))
            return [t for t in data if t.get('type') == 'page' and t.get('webSocketDebuggerUrl')]
        except Exception:
            return []

    def refresh(self) -> None:
        targets = self._targets()
        alive: set[str] = set()
        for target in targets:
            tid = target.get('id')
            if not tid:
                continue
            alive.add(tid)
            if tid not in self.pages:
                try:
                    page = _CDPConnection(target['webSocketDebuggerUrl'])
                    page.command('Runtime.enable', timeout=2)
                    try:
                        page.command('Page.enable', timeout=2)
                    except Exception:
                        pass
                    try:
                        page.command('Emulation.setEmulatedMedia', {'features': [{'name': 'prefers-color-scheme', 'value': 'light'}]})
                        page.command('Emulation.setAutoDarkModeOverride', {'enabled': False})
                    except Exception:
                        pass
                    try:
                        page.command('Page.addScriptToEvaluateOnNewDocument', {'source': _NO_CONTEXT_MENU_JS})
                        page.command('Runtime.evaluate', {'expression': _NO_CONTEXT_MENU_JS})
                        if self.app_mode:
                            page.command('Page.addScriptToEvaluateOnNewDocument', {'source': _APP_FULLSCREEN_JS})
                            page.command('Runtime.evaluate', {'expression': _APP_FULLSCREEN_JS})
                    except Exception:
                        pass
                    self.pages[tid] = page
                except Exception:
                    continue
        for tid in list(self.pages):
            if tid not in alive:
                try:
                    self.pages[tid].close()
                except Exception:
                    pass
                self.pages.pop(tid, None)
        visible: list[str] = []
        for tid, page in list(self.pages.items()):
            try:
                state = page.evaluate('document.visibilityState')
                focused = page.evaluate('document.hasFocus()')
                if state == 'visible':
                    visible.append(tid)
                if state == 'visible' and focused:
                    self.active_id = tid
            except Exception:
                continue
        if self.active_id not in self.pages:
            self.active_id = visible[0] if visible else next(iter(self.pages), None)
        self._update_metrics()

    def _update_metrics(self) -> None:
        page = self._active_page()
        if not page:
            return
        try:
            raw = page.evaluate('JSON.stringify({sx:window.screenX,sy:window.screenY,ow:window.outerWidth,oh:window.outerHeight,iw:window.innerWidth,ih:window.innerHeight,dpr:window.devicePixelRatio||1})')
            self._metrics = json.loads(raw)
            self._metrics_at = time.monotonic()
        except Exception:
            pass

    def _active_page(self) -> _CDPConnection | None:
        if self.active_id and self.active_id in self.pages:
            return self.pages[self.active_id]
        return next(iter(self.pages.values()), None)

    def _loop(self) -> None:
        while not self._stop.is_set():
            try:
                self.refresh()
            except Exception:
                pass
            self._stop.wait(1.0)

    def matches(self, pid: int, hwnd: int) -> bool:
        return int(hwnd) == self.hwnd or int(pid) == self.pid

    def _key(self, vk: int, scan: int, down: bool, chars: str) -> None:
        page = self._active_page()
        if not page:
            return
        ctrl = bool(self._mods & 2) or bool(user32.GetAsyncKeyState(VK_CONTROL) & 32768)
        alt = bool(self._mods & 1)
        if vk == 86 and ctrl and down:
            if self.paste_clipboard():
                return
        if down and (chars or vk in (8, 13)) and (time.monotonic() - self._focus_checked_at > 1.0):
            self._focus_checked_at = time.monotonic()
            try:
                page.evaluate(_FOCUS_EDITABLE_JS)
            except Exception:
                pass
        special = {8, 9, 13, 16, 17, 18, 27, 33, 34, 35, 36, 37, 38, 39, 40, 45, 46, 91, 92}
        names = {8: ('Backspace', 'Backspace'), 9: ('Tab', 'Tab'), 13: ('Enter', 'Enter'), 16: ('Shift', 'ShiftLeft'), 17: ('Control', 'ControlLeft'), 18: ('Alt', 'AltLeft'), 27: ('Escape', 'Escape'), 32: (' ', 'Space'), 33: ('PageUp', 'PageUp'), 34: ('PageDown', 'PageDown'), 35: ('End', 'End'), 36: ('Home', 'Home'), 37: ('ArrowLeft', 'ArrowLeft'), 38: ('ArrowUp', 'ArrowUp'), 39: ('ArrowRight', 'ArrowRight'), 40: ('ArrowDown', 'ArrowDown'), 45: ('Insert', 'Insert'), 46: ('Delete', 'Delete'), 91: ('Meta', 'MetaLeft'), 92: ('Meta', 'MetaRight')}
        if vk in (16, 17, 18, 91, 92):
            bit = {16: 8, 17: 2, 18: 1}.get(vk, 4)
            if down:
                self._mods |= bit
            else:
                self._mods &= ~bit
        if vk in names:
            key, code = names[vk]
        elif chars:
            key = chars
            code = ''
            if 65 <= vk <= 90:
                code = 'Key' + chr(vk)
            elif 48 <= vk <= 57:
                code = 'Digit' + chr(vk)
        else:
            key = chr(vk).lower() if 32 <= vk < 127 else ''
            code = ''
        if not key:
            return
        params = {'type': 'keyDown' if down else 'keyUp', 'key': key, 'code': code, 'windowsVirtualKeyCode': vk, 'nativeVirtualKeyCode': vk, 'modifiers': self._mods}
        if down and chars and (not ctrl) and (not alt) and (vk not in special):
            params['text'] = chars
            params['unmodifiedText'] = chars
        if vk == 13 and down:
            params['text'] = '\r'
        try:
            page.command('Input.dispatchKeyEvent', params)
        except Exception:
            pass

    def send_key(self, vk: int, scan: int, down: bool, chars: str) -> None:
        self._key(vk, scan, down, chars)

    def paste_clipboard(self) -> bool:
        now = time.monotonic()
        if now - self._last_paste_time < 0.35:
            return True
        self._last_paste_time = now
        page = self._active_page()
        if not page:
            self._last_paste_time = 0.0
            return False
        try:
            focused = page.evaluate(_FOCUS_EDITABLE_JS)
        except Exception:
            focused = False
        if not focused:
            _page_toast(page, 'No text box focused')
            self._last_paste_time = 0.0
            return False
        clip = _read_clipboard_text()
        if not clip:
            _page_toast(page, 'Clipboard empty')
            self._last_paste_time = 0.0
            return False
        try:
            page.command('Input.insertText', {'text': clip})
            _page_toast(page, 'Pasted')
            return True
        except Exception:
            _page_toast(page, 'Paste failed')
            self._last_paste_time = 0.0
            return False

    def copy_selection(self) -> bool:
        page = self._active_page()
        if not page:
            return False
        try:
            text = page.evaluate("String(window.getSelection ? window.getSelection().toString() : '')")
        except Exception:
            return False
        return _write_clipboard_text(str(text or ''))

    def _xy(self, screen_x: int, screen_y: int) -> tuple[float, float] | None:
        if not self._metrics or time.monotonic() - self._metrics_at > 2.0:
            self._update_metrics()
        m = self._metrics
        if not m:
            return None
        dpr = float(m.get('dpr') or 1.0)
        sx = float(m.get('sx') or 0.0)
        sy = float(m.get('sy') or 0.0)
        ow = float(m.get('ow') or 0.0)
        oh = float(m.get('oh') or 0.0)
        iw = float(m.get('iw') or 0.0)
        ih = float(m.get('ih') or 0.0)
        ox = sx + (ow - iw) / 2.0
        oy = sy + (oh - ih)
        return (screen_x / dpr - ox, screen_y / dpr - oy)

    def send_mouse(self, msg_type: int, screen_x: int, screen_y: int, mouse_data: int=0, buttons: int=0) -> None:
        page = self._active_page()
        if not page:
            return
        xy = self._xy(screen_x, screen_y)
        if not xy:
            return
        x, y = xy
        if msg_type == 512:
            now = time.monotonic()
            if now - self._last_move < 0.03:
                return
            self._last_move = now
            try:
                params = {'type': 'mouseMoved', 'x': x, 'y': y}
                if buttons:
                    params['buttons'] = int(buttons)
                page.command('Input.dispatchMouseEvent', params)
            except Exception:
                pass
            return
        button_map = {513: ('left', True), 514: ('left', False), 516: ('right', True), 517: ('right', False), 519: ('middle', True), 520: ('middle', False)}
        mapped = button_map.get(msg_type)
        if mapped:
            button, pressed = mapped
            try:
                params = {'type': 'mousePressed' if pressed else 'mouseReleased', 'x': x, 'y': y, 'button': button, 'clickCount': 1}
                if buttons:
                    params['buttons'] = int(buttons)
                page.command('Input.dispatchMouseEvent', params)
            except Exception:
                pass
            return
        if msg_type in (522, 526):
            delta = ctypes.c_short(mouse_data >> 16 & 65535).value
            try:
                if msg_type == 522:
                    params = {'type': 'mouseWheel', 'x': x, 'y': y, 'deltaX': 0, 'deltaY': -delta * 100.0 / 120.0}
                else:
                    params = {'type': 'mouseWheel', 'x': x, 'y': y, 'deltaX': delta * 100.0 / 120.0, 'deltaY': 0}
                page.command('Input.dispatchMouseEvent', params)
            except Exception:
                pass

    def new_tab(self) -> None:
        if not self.browser:
            return
        try:
            self.browser.command('Target.createTarget', {'url': _special_browser_home_url or _special_browser_start_url()})
        except Exception:
            pass

    def close_tab(self) -> None:
        if not self.browser or not self.active_id:
            return
        try:
            self.browser.command('Target.closeTarget', {'targetId': self.active_id})
        except Exception:
            pass

    def next_tab(self) -> None:
        if not self.browser or not self.pages:
            return
        ids = list(self.pages)
        if not ids:
            return
        try:
            idx = ids.index(self.active_id) if self.active_id in ids else -1
            nxt = ids[(idx + 1) % len(ids)]
            self.browser.command('Target.activateTarget', {'targetId': nxt})
            self.active_id = nxt
        except Exception:
            pass

    def toggle_fullscreen(self) -> None:
        if not self.browser or not self.active_id:
            return
        try:
            info = self.browser.command('Browser.getWindowForTarget', {'targetId': self.active_id})
            result = info.get('result', {})
            window_id = result.get('windowId')
            bounds = result.get('bounds', {}) or {}
            if not window_id:
                return
            state = bounds.get('windowState')
            if state == 'fullscreen':
                new_state = getattr(self, '_pre_fullscreen_state', 'normal') or 'normal'
            else:
                self._pre_fullscreen_state = state or 'normal'
                new_state = 'fullscreen'
            self.browser.command('Browser.setWindowBounds', {'windowId': window_id, 'bounds': {'windowState': new_state}})
        except Exception:
            pass

    def close(self) -> None:
        self._stop.set()
        for page in list(self.pages.values()):
            try:
                page.close()
            except Exception:
                pass
        self.pages.clear()
        if self.browser:
            try:
                self.browser.close()
            except Exception:
                pass
            self.browser = None
_special_browser_bridge: _SpecialBrowserBridge | None = None
_special_browser_pid: int = 0
_special_browser_hwnd: int = 0
_special_browser_port: int = 0
_special_browser_profile: str = ''
_special_browser_exe: str = 'chrome.exe'
_special_browser_mode: str = ''
_special_browser_home_url: str = ''
_special_control_server: ThreadingHTTPServer | None = None
_special_control_port: int = 0
_NO_CONTEXT_MENU_JS = "\n(function(){\n  if (window.__specialNoContextMenu) return;\n  window.__specialNoContextMenu = 1;\n  document.addEventListener('contextmenu', function(e){ e.preventDefault(); }, true);\n})();\n"
_APP_FULLSCREEN_JS = "\n(function(){\n  if (window.__specialFsBtn) return;\n  window.__specialFsBtn = 1;\n  function add(){\n    if (!document.documentElement) return;\n    var b = document.createElement('button');\n    b.textContent = '\\u26F6';\n    b.title = 'Fullscreen';\n    b.style.cssText = 'position:fixed;top:8px;right:8px;z-index:2147483647;' +\n      'width:34px;height:34px;border:1px solid #d9d4ca;border-radius:9px;' +\n      'background:rgba(255,255,255,.92);color:#1f2328;font:20px/1 Segoe UI,sans-serif;' +\n      'cursor:pointer;box-shadow:0 2px 8px rgba(0,0,0,.15);';\n    b.onclick = function(){\n      try {\n        if (document.fullscreenElement) document.exitFullscreen();\n        else document.documentElement.requestFullscreen();\n      } catch(e) {}\n    };\n    document.documentElement.appendChild(b);\n  }\n  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', add);\n  else add();\n})();\n"

class _SpecialControlHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        try:
            action = parse_qs(urlparse(self.path).query).get('action', [''])[0]
            bridge = globals().get('_special_browser_bridge')
            if bridge:
                if action == 'close':
                    bridge.close_tab()
                elif action == 'newtab':
                    bridge.new_tab()
                elif action == 'fullscreen':
                    bridge.toggle_fullscreen()
            self.send_response(204)
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Cache-Control', 'no-store')
            self.end_headers()
        except Exception:
            try:
                self.send_response(204)
                self.end_headers()
            except Exception:
                pass

    def log_message(self, *_args):
        pass

def _start_special_control_server() -> int:
    global _special_control_server, _special_control_port
    if _special_control_server is not None:
        return _special_control_port
    try:
        server = ThreadingHTTPServer(('127.0.0.1', 0), _SpecialControlHandler)
        server.daemon_threads = True
        _special_control_port = int(server.server_address[1])
        _special_control_server = server
        threading.Thread(target=server.serve_forever, name='special_control', daemon=True).start()
    except Exception:
        _special_control_server = None
        _special_control_port = 0
    return _special_control_port

def _special_browser_start_url() -> str:
    path = Path(_special_browser_profile or os.environ.get('LOCALAPPDATA', '.')) / 'start.html'
    return path.as_uri()

def _find_browser_executable() -> str | None:
    candidates = ['C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe', 'C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe', 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe', 'C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe', 'C:\\Program Files\\BraveSoftware\\Brave-Browser\\Application\\brave.exe']
    for candidate in candidates:
        if os.path.isfile(candidate):
            return candidate
    return None

def _write_special_browser_page(profile_dir: Path, control_port: int=0) -> Path:
    profile_dir.mkdir(parents=True, exist_ok=True)
    page = profile_dir / 'start.html'
    try:
        html = _SPECIAL_BROWSER_HTML.replace('__CONTROL_PORT__', str(int(control_port or 0)))
        page.write_text(html, encoding='utf-8')
    except Exception:
        pass
    return page

def _find_special_browser_window(timeout: float=10.0, preferred_pid: int=0, title_hint: str='') -> tuple[int, int]:
    end = time.time() + timeout
    while time.time() < end:
        found: list[tuple[int, int]] = []
        by_pid: list[tuple[int, int]] = []

        def cb(hwnd: wintypes.HWND, _lparam: int) -> bool:
            h = hwnd_value(hwnd)
            if not h or not user32.IsWindowVisible(h):
                return True
            buf = ctypes.create_unicode_buffer(256)
            user32.GetClassNameW(wintypes.HWND(h), buf, 256)
            if buf.value != 'Chrome_WidgetWin_1':
                return True
            pid = wintypes.DWORD()
            user32.GetWindowThreadProcessId(wintypes.HWND(h), ctypes.byref(pid))
            if not pid.value:
                return True
            if preferred_pid and int(pid.value) == int(preferred_pid):
                by_pid.append((h, int(pid.value)))
                return False
            title_buf = ctypes.create_unicode_buffer(512)
            user32.GetWindowTextW(wintypes.HWND(h), title_buf, 512)
            if 'Special Browser' in title_buf.value or 'start.html' in title_buf.value:
                found.append((h, int(pid.value)))
                return False
            if title_hint and title_hint.lower() in title_buf.value.lower():
                found.append((h, int(pid.value)))
                return False
            return True
        user32.EnumWindows(WNDENUMPROC(cb), 0)
        if by_pid:
            return by_pid[0]
        if found:
            return found[0]
        time.sleep(0.15)
    return (0, 0)

def open_special_browser(url: str | None=None, app_mode: bool=False):
    global _special_browser_bridge, _special_browser_pid, _special_browser_hwnd
    global _special_browser_port, _special_browser_profile, _special_browser_exe
    global _special_browser_mode, _special_browser_home_url
    _start_clipboard_watcher()
    mode = 'app' if app_mode else 'tabs'
    if _special_browser_bridge and _special_browser_hwnd and user32.IsWindow(wintypes.HWND(_special_browser_hwnd)) and (_special_browser_mode == mode):
        return (_special_browser_hwnd, _special_browser_pid, _special_browser_exe)
    exe = _find_browser_executable()
    if not exe:
        return None
    _special_browser_exe = os.path.basename(exe).lower()
    if app_mode:
        profile_dir = Path(os.environ.get('LOCALAPPDATA', str(Path.home()))) / 'SpecialBrowserApp'
        _special_browser_profile = str(profile_dir)
        _special_browser_home_url = url or 'https://chatgpt.com/'
        start_url = _special_browser_home_url
    else:
        profile_dir = Path(os.environ.get('LOCALAPPDATA', str(Path.home()))) / 'SpecialBrowser'
        _special_browser_profile = str(profile_dir)
        control_port = _start_special_control_server()
        _write_special_browser_page(profile_dir, control_port)
        start_url = _special_browser_start_url()
        _special_browser_home_url = start_url
    port_file = profile_dir / 'DevToolsActivePort'
    try:
        port_file.unlink()
    except Exception:
        pass
    args = [exe, '--user-data-dir=' + str(profile_dir), '--no-first-run', '--no-default-browser-check', '--disable-extensions', '--disable-backgrounding-occluded-windows', '--disable-renderer-backgrounding', '--disable-background-timer-throttling', '--disable-features=CalculateNativeWinOcclusion,WebContentsForceDark', '--force-light-mode', '--force-color-profile=srgb', '--window-size=1280,900', '--remote-debugging-port=0', '--remote-allow-origins=*']
    if app_mode:
        args += ['--hide-crash-restore-bubble', '--disable-session-crashed-bubble', '--app=' + start_url]
    else:
        args += ['--new-window', start_url]
    try:
        launched_pid = subprocess.Popen(args, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=_NO_WINDOW).pid
    except Exception:
        return None
    port = 0
    deadline = time.time() + 12.0
    while time.time() < deadline:
        try:
            if port_file.exists():
                lines = port_file.read_text(encoding='utf-8', errors='ignore').splitlines()
                if lines:
                    candidate = int(lines[0])
                    json.load(urllib.request.urlopen(f'http://127.0.0.1:{candidate}/json/version', timeout=1))
                    port = candidate
                    break
        except Exception:
            pass
        time.sleep(0.2)
    if not port:
        return None
    hwnd, pid = _find_special_browser_window(preferred_pid=launched_pid, title_hint=urlparse(start_url).hostname or '' if app_mode else '')
    if not hwnd:
        return None
    try:
        if _special_browser_bridge:
            _special_browser_bridge.close()
    except Exception:
        pass
    _special_browser_pid = pid
    _special_browser_hwnd = hwnd
    _special_browser_port = port
    _special_browser_mode = mode
    try:
        _special_browser_bridge = _SpecialBrowserBridge(port, pid, hwnd, app_mode=app_mode)
    except Exception:
        _special_browser_bridge = None
        return None
    logger.info('Special browser HWND %#x pid %d port %d mode=%s', hwnd, pid, port, mode)
    return (hwnd, pid, get_process_name(pid) or _special_browser_exe)

def open_special_app(url: str):
    return open_special_browser(url=url, app_mode=True)
import os
import threading
import time
from pathlib import Path
_AI_CHAT_CONFIG_DIR = Path(os.environ.get('LOCALAPPDATA') or str(Path.home())) / 'StudyChat'
_AI_CHAT_CONFIG_FILE = _AI_CHAT_CONFIG_DIR / 'config.json'
_AI_CHAT_SYSTEM_PROMPT = "You are a concise exam assistant. Answer the user's question directly. Show reasoning only when it helps. If the question is ambiguous, ask one short clarifying question. Do not mention this instruction."
_AI_CHAT_HISTORY_LIMIT = 24
_AI_CHAT_CLIP_LOCK = threading.Lock()
_AI_CHAT_CLIP_CACHE = {'text': ''}
_AI_CHAT_CLIP_WATCHER_STARTED = False

def _ai_chat_default_config() -> dict:
    return {'provider': 'gemini', 'api_key': '', 'model': 'gemini-2.5-flash', 'base_url': 'https://generativelanguage.googleapis.com/v1beta', 'temperature': 0.7}

def _ai_chat_load_config() -> dict:
    import json
    cfg = _ai_chat_default_config()
    try:
        raw = _AI_CHAT_CONFIG_FILE.read_text(encoding='utf-8')
        loaded = json.loads(raw)
        if isinstance(loaded, dict):
            cfg.update({k: v for k, v in loaded.items() if k in cfg})
    except (FileNotFoundError, OSError, ValueError):
        pass
    env_key = os.environ.get('GEMINI_API_KEY') or os.environ.get('STUDY_CHAT_API_KEY')
    if env_key and (not cfg.get('api_key')):
        cfg['api_key'] = env_key
    return cfg

def _ai_chat_save_config(cfg: dict) -> None:
    import json
    try:
        _AI_CHAT_CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        tmp = _AI_CHAT_CONFIG_FILE.with_suffix('.tmp')
        tmp.write_text(json.dumps(cfg, indent=2), encoding='utf-8')
        tmp.replace(_AI_CHAT_CONFIG_FILE)
    except OSError:
        pass

def _ai_chat_clipboard_now() -> str:
    import ctypes
    from ctypes import wintypes
    user32 = ctypes.windll.user32
    kernel32 = ctypes.windll.kernel32
    try:
        user32.OpenClipboard.argtypes = [wintypes.HWND]
        user32.OpenClipboard.restype = wintypes.BOOL
        user32.GetClipboardData.argtypes = [wintypes.UINT]
        user32.GetClipboardData.restype = wintypes.HANDLE
        user32.CloseClipboard.argtypes = []
        user32.CloseClipboard.restype = wintypes.BOOL
        kernel32.GlobalLock.argtypes = [wintypes.HANDLE]
        kernel32.GlobalLock.restype = ctypes.c_void_p
        kernel32.GlobalUnlock.argtypes = [wintypes.HANDLE]
        kernel32.GlobalUnlock.restype = wintypes.BOOL
    except Exception:
        pass
    for _ in range(6):
        try:
            if not user32.OpenClipboard(None):
                time.sleep(0.02)
                continue
            try:
                handle = user32.GetClipboardData(13)
                if not handle:
                    return ''
                pointer = kernel32.GlobalLock(handle)
                if not pointer:
                    return ''
                try:
                    return ctypes.wstring_at(pointer)
                finally:
                    kernel32.GlobalUnlock(handle)
            finally:
                user32.CloseClipboard()
        except Exception:
            time.sleep(0.02)
    return ''

def _ai_chat_start_clipboard_watcher() -> None:
    global _AI_CHAT_CLIP_WATCHER_STARTED
    if _AI_CHAT_CLIP_WATCHER_STARTED:
        return
    _AI_CHAT_CLIP_WATCHER_STARTED = True

    def loop() -> None:
        import ctypes
        user32 = ctypes.windll.user32
        last_seq = -1
        while True:
            try:
                seq = int(user32.GetClipboardSequenceNumber())
                if seq != last_seq:
                    last_seq = seq
                    text = _ai_chat_clipboard_now()
                    if text:
                        with _AI_CHAT_CLIP_LOCK:
                            _AI_CHAT_CLIP_CACHE['text'] = text
            except Exception:
                pass
            time.sleep(0.04)
    threading.Thread(target=loop, name='study-chat-clipboard', daemon=True).start()

def _ai_chat_clipboard_for_paste() -> str:
    text = _ai_chat_clipboard_now()
    if text:
        with _AI_CHAT_CLIP_LOCK:
            _AI_CHAT_CLIP_CACHE['text'] = text
        return text
    with _AI_CHAT_CLIP_LOCK:
        return _AI_CHAT_CLIP_CACHE['text']

def _ai_chat_request(cfg: dict, history: list[dict]) -> str:
    import json
    import urllib.error
    import urllib.request
    key = str(cfg.get('api_key') or '').strip()
    if not key:
        raise RuntimeError('No API key configured. Open Settings and add a key.')
    provider = str(cfg.get('provider') or 'gemini').lower()
    model = str(cfg.get('model') or '').strip() or 'gemini-2.5-flash'
    base_url = str(cfg.get('base_url') or '').strip().rstrip('/')
    temperature = float(cfg.get('temperature') or 0.7)
    recent = history[-_AI_CHAT_HISTORY_LIMIT:]
    if provider == 'gemini':
        if base_url.endswith('/models'):
            base_url = base_url[:-7]
        model_name = model.split('/')[-1]
        url = f'{base_url}/models/{model_name}:generateContent'
        contents = []
        for item in recent:
            role = 'model' if item.get('role') == 'assistant' else 'user'
            text = str(item.get('text') or '').strip()
            if text:
                contents.append({'role': role, 'parts': [{'text': text}]})
        payload = {'contents': contents, 'systemInstruction': {'parts': [{'text': _AI_CHAT_SYSTEM_PROMPT}]}, 'generationConfig': {'temperature': temperature, 'maxOutputTokens': 2048}}
        request = urllib.request.Request(url, data=json.dumps(payload).encode('utf-8'), headers={'Content-Type': 'application/json', 'x-goog-api-key': key}, method='POST')
        try:
            with urllib.request.urlopen(request, timeout=90) as response:
                raw = response.read().decode('utf-8', errors='replace')
        except urllib.error.HTTPError as exc:
            body = exc.read().decode('utf-8', errors='replace')
            raise RuntimeError(f'HTTP {exc.code}: {body[:300]}') from exc
        data = json.loads(raw)
        feedback = data.get('promptFeedback') or {}
        if feedback.get('blockReason'):
            raise RuntimeError(f"Blocked: {feedback.get('blockReason')}")
        candidates = data.get('candidates') or []
        if not candidates:
            raise RuntimeError('The API returned no candidates.')
        parts = (candidates[0].get('content') or {}).get('parts') or []
        text = ''.join((str(part.get('text') or '') for part in parts)).strip()
        if not text:
            raise RuntimeError('The API returned an empty answer.')
        return text
    if provider in ('openai', 'openai-compatible', 'compatible'):
        url = base_url + ('/chat/completions' if not base_url.endswith('/chat/completions') else '')
        messages = [{'role': 'system', 'content': _AI_CHAT_SYSTEM_PROMPT}]
        for item in recent:
            role = 'assistant' if item.get('role') == 'assistant' else 'user'
            text = str(item.get('text') or '').strip()
            if text:
                messages.append({'role': role, 'content': text})
        payload = {'model': model, 'messages': messages, 'temperature': temperature}
        request = urllib.request.Request(url, data=json.dumps(payload).encode('utf-8'), headers={'Content-Type': 'application/json', 'Authorization': f'Bearer {key}'}, method='POST')
        try:
            with urllib.request.urlopen(request, timeout=90) as response:
                raw = response.read().decode('utf-8', errors='replace')
        except urllib.error.HTTPError as exc:
            body = exc.read().decode('utf-8', errors='replace')
            raise RuntimeError(f'HTTP {exc.code}: {body[:300]}') from exc
        data = json.loads(raw)
        choices = data.get('choices') or []
        if not choices:
            raise RuntimeError('The API returned no choices.')
        text = str((choices[0].get('message') or {}).get('content') or '').strip()
        if not text:
            raise RuntimeError('The API returned an empty answer.')
        return text
    raise RuntimeError(f'Unknown provider: {provider}')

def run_ai_chat() -> None:
    import tkinter as tk
    from tkinter import messagebox, ttk
    _ai_chat_start_clipboard_watcher()
    bg = '#f5f2ec'
    panel = '#fffdf8'
    ink = '#2a2622'
    muted = '#6b6257'
    accent = '#7a5c3e'
    line = '#d8d0c3'
    root = tk.Tk()
    root.title('Study Chat')
    root.geometry('640x760')
    root.minsize(480, 540)
    root.configure(bg=bg)
    cfg = _ai_chat_load_config()
    messages: list[dict] = []
    busy = {'value': False}
    header = tk.Frame(root, bg=bg)
    header.pack(fill='x', padx=14, pady=(12, 6))
    title = tk.Label(header, text='Study Chat', bg=bg, fg=ink, font=('Segoe UI', 15, 'bold'))
    title.pack(side='left')
    status = tk.Label(header, text='', bg=bg, fg=muted, font=('Segoe UI', 9), anchor='e')
    status.pack(side='right')
    toolbar = tk.Frame(root, bg=bg)
    toolbar.pack(fill='x', padx=14, pady=(0, 8))

    def flat_button(parent, text, command, **kwargs):
        return tk.Button(parent, text=text, command=command, relief='flat', bd=0, bg='#e8e1d6', fg=ink, activebackground='#ddd3c5', activeforeground=ink, padx=10, pady=4, font=('Segoe UI', 9), **kwargs)

    def set_status(text: str) -> None:
        status.configure(text=text)
    transcript_frame = tk.Frame(root, bg=bg)
    transcript_frame.pack(fill='both', expand=True, padx=14)
    transcript = tk.Text(transcript_frame, wrap='word', state='disabled', bg=panel, fg=ink, relief='flat', bd=0, padx=12, pady=10, font=('Segoe UI', 10), insertbackground=ink)
    scroll = tk.Scrollbar(transcript_frame, command=transcript.yview, bg=bg)
    transcript.configure(yscrollcommand=scroll.set)
    transcript.pack(side='left', fill='both', expand=True)
    scroll.pack(side='right', fill='y')
    transcript.tag_configure('user', foreground=accent, font=('Segoe UI', 10, 'bold'))
    transcript.tag_configure('assistant', foreground=ink, font=('Segoe UI', 10))
    transcript.tag_configure('system', foreground='#9a3b2f', font=('Segoe UI', 9))

    def append(role: str, text: str) -> None:
        transcript.configure(state='normal')
        tag = 'user' if role == 'You' else 'assistant' if role == 'AI' else 'system'
        transcript.insert('end', role + '\n', tag)
        transcript.insert('end', text.strip() + '\n\n', 'assistant' if tag != 'system' else 'system')
        transcript.configure(state='disabled')
        transcript.see('end')
    input_frame = tk.Frame(root, bg=bg)
    input_frame.pack(fill='x', padx=14, pady=(8, 4))
    input_box = tk.Text(input_frame, height=5, wrap='word', bg=panel, fg=ink, relief='flat', bd=0, padx=10, pady=8, font=('Segoe UI', 10), insertbackground=ink, highlightthickness=1, highlightbackground=line, highlightcolor=accent)
    input_box.pack(fill='x')
    footer = tk.Frame(root, bg=bg)
    footer.pack(fill='x', padx=14, pady=(0, 12))
    hint = tk.Label(footer, text='Enter sends · Shift+Enter newline · Ctrl+V pastes', bg=bg, fg=muted, font=('Segoe UI', 8), anchor='w')
    hint.pack(side='left')
    send_btn = tk.Button(footer, text='Send', command=lambda: send_message(), relief='flat', bd=0, bg=accent, fg='#fffdf8', activebackground='#63482f', activeforeground='#fffdf8', padx=18, pady=6, font=('Segoe UI', 10, 'bold'))
    send_btn.pack(side='right')

    def open_settings() -> None:
        top = tk.Toplevel(root)
        top.title('Study Chat Settings')
        top.configure(bg=bg)
        top.transient(root)
        top.resizable(False, False)
        top.grab_set()
        provider_var = tk.StringVar(value='Gemini' if cfg.get('provider') == 'gemini' else 'OpenAI-compatible')
        key_var = tk.StringVar(value=str(cfg.get('api_key') or ''))
        model_var = tk.StringVar(value=str(cfg.get('model') or ''))
        base_var = tk.StringVar(value=str(cfg.get('base_url') or ''))
        body = tk.Frame(top, bg=bg)
        body.pack(fill='both', expand=True, padx=16, pady=14)
        rows = [('Provider', ttk.Combobox(body, textvariable=provider_var, values=['Gemini', 'OpenAI-compatible'], state='readonly', width=28)), ('API key', tk.Entry(body, textvariable=key_var, show='*', width=31)), ('Model', tk.Entry(body, textvariable=model_var, width=31)), ('Base URL', tk.Entry(body, textvariable=base_var, width=31))]
        for row, (label_text, widget) in enumerate(rows):
            tk.Label(body, text=label_text, bg=bg, fg=ink, anchor='w', font=('Segoe UI', 9)).grid(row=row, column=0, sticky='w', pady=6)
            widget.grid(row=row, column=1, sticky='ew', pady=6)
        tk.Label(body, text='Gemini: get a key at aistudio.google.com/apikey\nOpenAI-compatible: use any /chat/completions endpoint.', bg=bg, fg=muted, justify='left', font=('Segoe UI', 8)).grid(row=len(rows), column=0, columnspan=2, sticky='w', pady=(4, 10))
        body.columnconfigure(1, weight=1)

        def save() -> None:
            cfg['provider'] = 'gemini' if provider_var.get() == 'Gemini' else 'openai'
            cfg['api_key'] = key_var.get().strip()
            cfg['model'] = model_var.get().strip() or ('gemini-2.5-flash' if cfg['provider'] == 'gemini' else 'gpt-4o-mini')
            cfg['base_url'] = base_var.get().strip() or ('https://generativelanguage.googleapis.com/v1beta' if cfg['provider'] == 'gemini' else 'https://api.openai.com/v1')
            _ai_chat_save_config(cfg)
            set_status('Key saved' if cfg['api_key'] else 'Set an API key')
            top.destroy()
        actions = tk.Frame(top, bg=bg)
        actions.pack(fill='x', padx=16, pady=(0, 14))
        flat_button(actions, 'Cancel', top.destroy).pack(side='right')
        tk.Button(actions, text='Save', command=save, relief='flat', bd=0, bg=accent, fg='#fffdf8', activebackground='#63482f', activeforeground='#fffdf8', padx=16, pady=4, font=('Segoe UI', 9, 'bold')).pack(side='right', padx=(0, 8))
        top.update_idletasks()
        top.geometry(f'+{root.winfo_rootx() + 40}+{root.winfo_rooty() + 80}')
        key_entry = rows[1][1]
        key_entry.focus_set()

    def paste_clipboard() -> None:
        text = _ai_chat_clipboard_for_paste()
        if text:
            input_box.insert('insert', text)
            set_status('Pasted')
        else:
            set_status('Clipboard is empty')

    def copy_last_answer() -> None:
        for item in reversed(messages):
            if item.get('role') == 'assistant' and item.get('text'):
                root.clipboard_clear()
                root.clipboard_append(str(item['text']))
                set_status('Copied last answer')
                return
        set_status('No answer to copy')

    def new_chat() -> None:
        if busy['value']:
            return
        messages.clear()
        transcript.configure(state='normal')
        transcript.delete('1.0', 'end')
        transcript.configure(state='disabled')
        set_status('New chat')

    def finish_reply(text: str) -> None:
        busy['value'] = False
        send_btn.configure(state='normal')
        append('AI', text)
        messages.append({'role': 'assistant', 'text': text})
        set_status('Ready')

    def fail_reply(error: str) -> None:
        busy['value'] = False
        send_btn.configure(state='normal')
        append('System', error)
        set_status('Error')

    def worker(snapshot_cfg: dict, snapshot_messages: list[dict]) -> None:
        try:
            answer = _ai_chat_request(snapshot_cfg, snapshot_messages)
        except Exception as exc:
            message = str(exc) or exc.__class__.__name__
            root.after(0, lambda msg=message: fail_reply(msg))
        else:
            root.after(0, lambda reply=answer: finish_reply(reply))

    def send_message() -> None:
        if busy['value']:
            return
        text = input_box.get('1.0', 'end-1c').strip()
        if not text:
            return
        if not str(cfg.get('api_key') or '').strip():
            set_status('Set an API key first')
            open_settings()
            return
        append('You', text)
        messages.append({'role': 'user', 'text': text})
        input_box.delete('1.0', 'end')
        busy['value'] = True
        send_btn.configure(state='disabled')
        set_status('Thinking…')
        snapshot_cfg = dict(cfg)
        snapshot_messages = list(messages)
        threading.Thread(target=worker, args=(snapshot_cfg, snapshot_messages), daemon=True).start()

    def on_return(event) -> str | None:
        if event.state & 1:
            return None
        send_message()
        return 'break'

    def on_ctrl_v(_event) -> str:
        paste_clipboard()
        return 'break'
    flat_button(toolbar, 'Settings', open_settings).pack(side='left')
    flat_button(toolbar, 'New', new_chat).pack(side='left', padx=(6, 0))
    flat_button(toolbar, 'Paste', paste_clipboard).pack(side='left', padx=(6, 0))
    flat_button(toolbar, 'Copy last', copy_last_answer).pack(side='left', padx=(6, 0))
    input_box.bind('<Return>', on_return)
    input_box.bind('<Control-v>', on_ctrl_v)
    input_box.bind('<Control-V>', on_ctrl_v)
    input_box.bind('<Control-Return>', lambda _e: (send_message(), 'break')[1])
    root.bind('<Control-Return>', lambda _e: (send_message(), 'break')[1])
    set_status('Ready' if cfg.get('api_key') else 'Set an API key in Settings')
    append('System', 'Study Chat is native: no Chrome, no CDP. Set your API key in Settings, then type or paste.')
    root.after(120, lambda: input_box.focus_set())
    root.mainloop()

def launch_ai_chat() -> bool:
    import subprocess
    import sys
    script = ''
    for raw in (globals().get('_script_path'), sys.argv[0] if sys.argv else ''):
        try:
            candidate = Path(str(raw)).resolve() if raw else None
            if candidate and candidate.is_file() and (candidate.suffix.lower() == '.py'):
                script = str(candidate)
                break
        except Exception:
            continue
    if not script:
        return False
    executable = sys.executable
    try:
        pythonw = Path(executable).with_name('pythonw.exe')
        if pythonw.exists():
            executable = str(pythonw)
    except Exception:
        pass
    flags = getattr(subprocess, 'CREATE_NO_WINDOW', 0)
    try:
        subprocess.Popen([executable, script, '--ai-chat'], cwd=str(Path(script).parent), creationflags=flags, close_fds=True)
        return True
    except OSError:
        return False
_SC_MAIN_CLASS = 'StudyChatNativeMain'
_SC_SETTINGS_CLASS = 'StudyChatNativeSettings'
_SC_WM_APP_PING = 32768 + 17
_SC_WM_CLIPBOARDUPDATE = 797
_SC_ID_SEND = 1001
_SC_ID_SETTINGS = 1002
_SC_ID_NEW = 1003
_SC_ID_PASTE = 1004
_SC_ID_COPY = 1005
_SC_ID_SAVE = 2001
_SC_ID_CANCEL = 2002
_SC_ID_PROVIDER = 2101
_SC_ID_KEY = 2102
_SC_ID_MODEL = 2103
_SC_ID_BASE = 2104
_SC_EM_REPLACESEL = 194
_SC_EM_SETSEL = 177
_SC_EM_SCROLLCARET = 183
_SC_EM_GETSEL = 176
_SC_WM_SETFONT = 48
_SC_WM_CTLCOLORSTATIC = 312
_SC_WM_CTLCOLOREDIT = 307
_SC_WS_CHILD = 1073741824
_SC_WS_VISIBLE = 268435456
_SC_WS_TABSTOP = 65536
_SC_WS_VSCROLL = 2097152
_SC_WS_BORDER = 8388608
_SC_WS_EX_CLIENTEDGE = 512
_SC_ES_MULTILINE = 4
_SC_ES_AUTOVSCROLL = 64
_SC_ES_AUTOHSCROLL = 128
_SC_ES_READONLY = 2048
_SC_ES_WANTRETURN = 4096
_SC_BS_PUSHBUTTON = 0
_SC_SS_LEFT = 0
_SC_SS_RIGHT = 2
_SC_CBS_DROPDOWNLIST = 3
_SC_CB_ADDSTRING = 323
_SC_CB_GETCURSEL = 327
_SC_CB_SETCURSEL = 334
_SC_GWLP_WNDPROC = -4
_SC_VK_RETURN = 13
_SC_VK_SHIFT = 16
_SC_VK_CONTROL = 17
_SC_VK_V = 86
_SC_COLOR_BG = 15528693
_SC_COLOR_PANEL = 16317951
_SC_COLOR_INK = 2237994
_SC_COLOR_MUTED = 5726827
_SC_COLOR_LINE = 12832984
_SC_WNDPROC = ctypes.WINFUNCTYPE(ctypes.c_longlong, wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM)
_SC_GDI = ctypes.windll.gdi32

def _sc_debug(message: str) -> None:
    if not os.environ.get('STUDY_CHAT_DEBUG'):
        return
    try:
        with open(Path(os.environ.get('TEMP') or '.') / 'study_chat_debug.log', 'a', encoding='utf-8') as handle:
            handle.write(message + '\n')
    except OSError:
        pass

class _SC_WNDCLASSEXW(ctypes.Structure):
    _fields_ = [('cbSize', wintypes.UINT), ('style', wintypes.UINT), ('lpfnWndProc', _SC_WNDPROC), ('cbClsExtra', ctypes.c_int), ('cbWndExtra', ctypes.c_int), ('hInstance', wintypes.HINSTANCE), ('hIcon', wintypes.HICON), ('hCursor', wintypes.HANDLE), ('hbrBackground', wintypes.HBRUSH), ('lpszMenuName', wintypes.LPCWSTR), ('lpszClassName', wintypes.LPCWSTR), ('hIconSm', wintypes.HICON)]
_SC_STATE: dict = {}
_SC_SETTINGS: dict = {}
_SC_RESULTS: 'queue.Queue' = None
_SC_MAIN_PROC = None
_SC_SETTINGS_PROC = None
_SC_INPUT_PROC = None
_SC_OLD_INPUT_PROC = 0
_SC_FONT = 0
_SC_FONT_BOLD = 0
_SC_FONT_TITLE = 0
_SC_BRUSH_BG = 0
_SC_BRUSH_PANEL = 0
_SC_BRUSH_LINE = 0

def _sc_init_prototypes() -> None:
    u = user32
    u.CreateWindowExW.argtypes = [wintypes.DWORD, wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.DWORD, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, wintypes.HWND, wintypes.HMENU, wintypes.HINSTANCE, wintypes.LPVOID]
    u.CreateWindowExW.restype = wintypes.HWND
    u.DefWindowProcW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
    u.DefWindowProcW.restype = ctypes.c_longlong
    u.SendMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
    u.SendMessageW.restype = ctypes.c_longlong
    u.PostMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
    u.PostMessageW.restype = wintypes.BOOL
    u.GetMessageW.argtypes = [ctypes.POINTER(wintypes.MSG), wintypes.HWND, wintypes.UINT, wintypes.UINT]
    u.GetMessageW.restype = wintypes.BOOL
    u.TranslateMessage.argtypes = [ctypes.POINTER(wintypes.MSG)]
    u.TranslateMessage.restype = wintypes.BOOL
    u.DispatchMessageW.argtypes = [ctypes.POINTER(wintypes.MSG)]
    u.DispatchMessageW.restype = ctypes.c_longlong
    u.SetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPCWSTR]
    u.SetWindowTextW.restype = wintypes.BOOL
    u.GetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
    u.GetWindowTextW.restype = ctypes.c_int
    u.GetWindowTextLengthW.argtypes = [wintypes.HWND]
    u.GetWindowTextLengthW.restype = ctypes.c_int
    u.MoveWindow.argtypes = [wintypes.HWND, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, wintypes.BOOL]
    u.MoveWindow.restype = wintypes.BOOL
    u.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
    u.ShowWindow.restype = wintypes.BOOL
    u.UpdateWindow.argtypes = [wintypes.HWND]
    u.UpdateWindow.restype = wintypes.BOOL
    u.EnableWindow.argtypes = [wintypes.HWND, wintypes.BOOL]
    u.EnableWindow.restype = wintypes.BOOL
    u.SetFocus.argtypes = [wintypes.HWND]
    u.SetFocus.restype = wintypes.HWND
    u.DestroyWindow.argtypes = [wintypes.HWND]
    u.DestroyWindow.restype = wintypes.BOOL
    u.GetClientRect.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.RECT)]
    u.GetClientRect.restype = wintypes.BOOL
    u.GetKeyState.argtypes = [ctypes.c_int]
    u.GetKeyState.restype = ctypes.c_short
    u.SetWindowLongPtrW.argtypes = [wintypes.HWND, ctypes.c_int, ctypes.c_void_p]
    u.SetWindowLongPtrW.restype = ctypes.c_void_p
    u.CallWindowProcW.argtypes = [ctypes.c_void_p, wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
    u.CallWindowProcW.restype = ctypes.c_longlong
    u.RegisterClassExW.argtypes = [ctypes.POINTER(_SC_WNDCLASSEXW)]
    u.RegisterClassExW.restype = wintypes.ATOM
    u.LoadCursorW.argtypes = [wintypes.HINSTANCE, ctypes.c_void_p]
    u.LoadCursorW.restype = wintypes.HANDLE
    g = _SC_GDI
    g.CreateSolidBrush.argtypes = [wintypes.DWORD]
    g.CreateSolidBrush.restype = wintypes.HBRUSH
    g.SetBkColor.argtypes = [wintypes.HDC, wintypes.DWORD]
    g.SetBkColor.restype = wintypes.DWORD
    g.SetTextColor.argtypes = [wintypes.HDC, wintypes.DWORD]
    g.SetTextColor.restype = wintypes.DWORD
    g.CreateFontW.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, wintypes.DWORD, wintypes.DWORD, wintypes.DWORD, wintypes.DWORD, wintypes.DWORD, wintypes.DWORD, wintypes.DWORD, wintypes.DWORD, wintypes.LPCWSTR]
    g.CreateFontW.restype = wintypes.HFONT
    u.SetForegroundWindow.argtypes = [wintypes.HWND]
    u.SetForegroundWindow.restype = wintypes.BOOL
    u.GetDlgItem.argtypes = [wintypes.HWND, ctypes.c_int]
    u.GetDlgItem.restype = wintypes.HWND
    u.MessageBoxW.argtypes = [wintypes.HWND, wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.UINT]
    u.MessageBoxW.restype = ctypes.c_int
    u.AddClipboardFormatListener.argtypes = [wintypes.HWND]
    u.AddClipboardFormatListener.restype = wintypes.BOOL

def _sc_get_text(hwnd: int) -> str:
    length = int(user32.GetWindowTextLengthW(wintypes.HWND(hwnd)))
    if length <= 0:
        return ''
    buf = ctypes.create_unicode_buffer(length + 1)
    user32.GetWindowTextW(wintypes.HWND(hwnd), buf, length + 1)
    return buf.value

def _sc_set_text(hwnd: int, text: str) -> None:
    user32.SetWindowTextW(wintypes.HWND(hwnd), text)

def _sc_font_for(hwnd: int, font: int) -> None:
    user32.SendMessageW(wintypes.HWND(hwnd), _SC_WM_SETFONT, wintypes.WPARAM(font), wintypes.LPARAM(1))

def _sc_append(role: str, text: str) -> None:
    transcript = _SC_STATE.get('transcript')
    if not transcript:
        return
    payload = f'{role}\n{str(text).strip()}\n\n'
    current = _sc_get_text(transcript)
    _sc_set_text(transcript, current + payload)
    user32.SendMessageW(wintypes.HWND(transcript), _SC_EM_SCROLLCARET, 0, 0)

def _sc_status(text: str) -> None:
    status = _SC_STATE.get('status')
    if status:
        _sc_set_text(status, text)

def _sc_clear_input() -> None:
    box = _SC_STATE.get('input')
    if box:
        _sc_set_text(box, '')

def _sc_get_input() -> str:
    box = _SC_STATE.get('input')
    return _sc_get_text(box) if box else ''

def _sc_worker(cfg: dict, messages: list[dict]) -> None:
    try:
        answer = _ai_chat_request(cfg, messages)
    except Exception as exc:
        message = str(exc) or exc.__class__.__name__
        _SC_RESULTS.put((False, message))
    else:
        _SC_RESULTS.put((True, answer))
    hwnd = _SC_STATE.get('hwnd')
    if hwnd:
        user32.PostMessageW(wintypes.HWND(hwnd), _SC_WM_APP_PING, 0, 0)

def _sc_send() -> None:
    if _SC_STATE.get('busy'):
        return
    text = _sc_get_input().strip()
    if not text:
        return
    cfg = _SC_STATE.get('cfg') or {}
    if not str(cfg.get('api_key') or '').strip():
        _sc_status('Set an API key in Settings')
        _sc_open_settings()
        return
    _sc_append('You', text)
    _SC_STATE.setdefault('messages', []).append({'role': 'user', 'text': text})
    _sc_clear_input()
    _SC_STATE['busy'] = True
    send_btn = _SC_STATE.get('send')
    if send_btn:
        user32.EnableWindow(wintypes.HWND(send_btn), False)
    _sc_status('Thinking…')
    threading.Thread(target=_sc_worker, args=(dict(cfg), list(_SC_STATE.get('messages') or [])), daemon=True).start()

def _sc_paste() -> None:
    now = time.monotonic()
    if now - float(_SC_STATE.get('last_paste', 0.0) or 0.0) < 0.35:
        return
    _SC_STATE['last_paste'] = now
    try:
        text = _ai_chat_clipboard_for_paste()
    except Exception:
        text = ''
    _sc_debug(f'paste called len={len(text)}')
    if not text:
        _SC_STATE['last_paste'] = 0.0
        _sc_status('Clipboard is empty')
        return
    box = _SC_STATE.get('input')
    if not box:
        _SC_STATE['last_paste'] = 0.0
        return
    current = _sc_get_text(box)
    _sc_set_text(box, current + text)
    _sc_status('Pasted')

def _sc_copy_last() -> None:
    for item in reversed(_SC_STATE.get('messages') or []):
        if item.get('role') == 'assistant' and item.get('text'):
            writer = globals().get('_write_clipboard_text')
            if callable(writer) and writer(str(item['text'])):
                _sc_status('Copied last answer')
            else:
                _sc_status('Copy failed')
            return
    _sc_status('No answer to copy')

def _sc_new_chat() -> None:
    if _SC_STATE.get('busy'):
        return
    _SC_STATE['messages'] = []
    transcript = _SC_STATE.get('transcript')
    if transcript:
        _sc_set_text(transcript, '')
    _sc_status('New chat')

def _sc_drain_results() -> None:
    if _SC_RESULTS is None:
        return
    while True:
        try:
            ok, text = _SC_RESULTS.get_nowait()
        except Exception:
            break
        _SC_STATE['busy'] = False
        send_btn = _SC_STATE.get('send')
        if send_btn:
            user32.EnableWindow(wintypes.HWND(send_btn), True)
        if ok:
            _sc_append('AI', text)
            _SC_STATE.setdefault('messages', []).append({'role': 'assistant', 'text': text})
            _sc_status('Ready')
        else:
            _sc_append('System', text)
            _sc_status('Error')

def _sc_close_settings() -> None:
    main = _SC_STATE.get('hwnd')
    settings = _SC_SETTINGS.get('hwnd')
    if main:
        user32.EnableWindow(wintypes.HWND(main), True)
    if settings:
        user32.DestroyWindow(wintypes.HWND(settings))
    _SC_SETTINGS.clear()

def _sc_open_settings() -> None:
    main = _SC_STATE.get('hwnd')
    if not main or _SC_SETTINGS.get('hwnd'):
        return
    cfg = _SC_STATE.get('cfg') or _ai_chat_load_config()
    user32.EnableWindow(wintypes.HWND(main), False)
    _SC_SETTINGS.clear()
    _SC_SETTINGS['cfg'] = cfg
    settings = user32.CreateWindowExW(0, _SC_SETTINGS_CLASS, 'Study Chat Settings', 13565952 | 524288, 0, 0, 540, 360, main, None, kernel32.GetModuleHandleW(None), None)
    if not settings:
        user32.EnableWindow(wintypes.HWND(main), True)
        return
    _SC_SETTINGS['hwnd'] = int(settings)
    _SC_SETTINGS['cfg'] = cfg
    user32.ShowWindow(wintypes.HWND(settings), 1)
    user32.UpdateWindow(wintypes.HWND(settings))
    rect = wintypes.RECT()
    user32.GetWindowRect(wintypes.HWND(main), ctypes.byref(rect))
    user32.SetWindowPos(wintypes.HWND(settings), None, rect.left + max(0, (rect.right - rect.left - 540) // 2), rect.top + max(0, (rect.bottom - rect.top - 360) // 2), 540, 360, 4 | 16)

def _sc_settings_wndproc(hwnd, msg, wparam, lparam):
    try:
        if msg == 1:
            font = _SC_FONT
            bg = _SC_BRUSH_BG
            _SC_SETTINGS['controls'] = {}
            labels = [('Provider', 18, 18, 100, 22), ('API key', 18, 54, 100, 22), ('Model', 18, 90, 100, 22), ('Base URL', 18, 126, 100, 22)]
            for text, x, y, w, h in labels:
                ctrl = user32.CreateWindowExW(0, 'STATIC', text, _SC_WS_CHILD | _SC_WS_VISIBLE | _SC_SS_LEFT, x, y, w, h, hwnd, None, kernel32.GetModuleHandleW(None), None)
                _sc_font_for(ctrl, font)
            combo = user32.CreateWindowExW(0, 'COMBOBOX', '', _SC_WS_CHILD | _SC_WS_VISIBLE | _SC_WS_TABSTOP | _SC_CBS_DROPDOWNLIST | _SC_WS_VSCROLL, 130, 16, 380, 200, hwnd, _SC_ID_PROVIDER, kernel32.GetModuleHandleW(None), None)
            key = user32.CreateWindowExW(_SC_WS_EX_CLIENTEDGE, 'EDIT', '', _SC_WS_CHILD | _SC_WS_VISIBLE | _SC_WS_TABSTOP | _SC_ES_AUTOHSCROLL, 130, 52, 380, 24, hwnd, _SC_ID_KEY, kernel32.GetModuleHandleW(None), None)
            model = user32.CreateWindowExW(_SC_WS_EX_CLIENTEDGE, 'EDIT', '', _SC_WS_CHILD | _SC_WS_VISIBLE | _SC_WS_TABSTOP | _SC_ES_AUTOHSCROLL, 130, 88, 380, 24, hwnd, _SC_ID_MODEL, kernel32.GetModuleHandleW(None), None)
            base = user32.CreateWindowExW(_SC_WS_EX_CLIENTEDGE, 'EDIT', '', _SC_WS_CHILD | _SC_WS_VISIBLE | _SC_WS_TABSTOP | _SC_ES_AUTOHSCROLL, 130, 124, 380, 24, hwnd, _SC_ID_BASE, kernel32.GetModuleHandleW(None), None)
            for ctrl in (key, model, base):
                user32.SendMessageW(wintypes.HWND(ctrl), _SC_WM_SETFONT, wintypes.WPARAM(font), wintypes.LPARAM(1))
            hint = user32.CreateWindowExW(0, 'STATIC', 'Gemini: create a key at aistudio.google.com/apikey\nOpenAI-compatible: any /chat/completions endpoint.', _SC_WS_CHILD | _SC_WS_VISIBLE | _SC_SS_LEFT, 18, 164, 492, 44, hwnd, None, kernel32.GetModuleHandleW(None), None)
            _sc_font_for(hint, font)
            save = user32.CreateWindowExW(0, 'BUTTON', 'Save', _SC_WS_CHILD | _SC_WS_VISIBLE | _SC_WS_TABSTOP | _SC_BS_PUSHBUTTON, 350, 286, 80, 28, hwnd, _SC_ID_SAVE, kernel32.GetModuleHandleW(None), None)
            cancel = user32.CreateWindowExW(0, 'BUTTON', 'Cancel', _SC_WS_CHILD | _SC_WS_VISIBLE | _SC_WS_TABSTOP | _SC_BS_PUSHBUTTON, 438, 286, 80, 28, hwnd, _SC_ID_CANCEL, kernel32.GetModuleHandleW(None), None)
            for ctrl in (save, cancel):
                _sc_font_for(ctrl, font)
            cfg = _SC_SETTINGS.get('cfg') or _ai_chat_default_config()
            user32.SendMessageW(wintypes.HWND(combo), _SC_CB_ADDSTRING, 0, wintypes.LPARAM(ctypes.cast(ctypes.c_wchar_p('Gemini'), ctypes.c_void_p).value or 0))
            user32.SendMessageW(wintypes.HWND(combo), _SC_CB_ADDSTRING, 0, wintypes.LPARAM(ctypes.cast(ctypes.c_wchar_p('OpenAI-compatible'), ctypes.c_void_p).value or 0))
            user32.SendMessageW(wintypes.HWND(combo), _SC_CB_SETCURSEL, wintypes.WPARAM(0 if cfg.get('provider') == 'gemini' else 1), 0)
            user32.SendMessageW(wintypes.HWND(combo), _SC_WM_SETFONT, wintypes.WPARAM(font), wintypes.LPARAM(1))
            _sc_set_text(key, str(cfg.get('api_key') or ''))
            _sc_set_text(model, str(cfg.get('model') or ''))
            _sc_set_text(base, str(cfg.get('base_url') or ''))
            _SC_SETTINGS.update({'combo': int(combo), 'key': int(key), 'model': int(model), 'base': int(base)})
            user32.SetFocus(wintypes.HWND(key))
            return 0
        if msg == 273:
            ctrl_id = int(wparam) & 65535
            if ctrl_id == _SC_ID_SAVE:
                cfg = dict(_SC_SETTINGS.get('cfg') or _ai_chat_default_config())
                provider_index = int(user32.SendMessageW(wintypes.HWND(_SC_SETTINGS.get('combo')), _SC_CB_GETCURSEL, 0, 0))
                cfg['provider'] = 'gemini' if provider_index == 0 else 'openai'
                cfg['api_key'] = _sc_get_text(_SC_SETTINGS.get('key')).strip()
                cfg['model'] = _sc_get_text(_SC_SETTINGS.get('model')).strip() or ('gemini-2.5-flash' if cfg['provider'] == 'gemini' else 'gpt-4o-mini')
                cfg['base_url'] = _sc_get_text(_SC_SETTINGS.get('base')).strip() or ('https://generativelanguage.googleapis.com/v1beta' if cfg['provider'] == 'gemini' else 'https://api.openai.com/v1')
                _ai_chat_save_config(cfg)
                _SC_STATE['cfg'] = cfg
                _sc_status('Key saved' if cfg.get('api_key') else 'Set an API key')
                _sc_close_settings()
                return 0
            if ctrl_id == _SC_ID_CANCEL:
                _sc_close_settings()
                return 0
        if msg == 16:
            _sc_close_settings()
            return 0
        if msg == _SC_WM_CTLCOLORSTATIC or msg == _SC_WM_CTLCOLOREDIT:
            _SC_GDI.SetBkColor(wintypes.HDC(wparam), _SC_COLOR_BG if msg == _SC_WM_CTLCOLORSTATIC else _SC_COLOR_PANEL)
            _SC_GDI.SetTextColor(wintypes.HDC(wparam), _SC_COLOR_INK)
            return _SC_BRUSH_BG if msg == _SC_WM_CTLCOLORSTATIC else _SC_BRUSH_PANEL
    except Exception:
        pass
    return user32.DefWindowProcW(hwnd, msg, wparam, lparam)

def _sc_input_subclass(hwnd, msg, wparam, lparam):
    try:
        _sc_debug(f'input msg={msg:#x} wparam={int(wparam):#x} old={_SC_OLD_INPUT_PROC:#x}')
        if msg == 256:
            if int(wparam) == _SC_VK_RETURN:
                if user32.GetAsyncKeyState(_SC_VK_SHIFT) & 32768:
                    return user32.CallWindowProcW(_SC_OLD_INPUT_PROC, hwnd, msg, wparam, lparam)
                _sc_send()
                return 0
            if int(wparam) == _SC_VK_V and user32.GetAsyncKeyState(_SC_VK_CONTROL) & 32768:
                _sc_paste()
                return 0
        if msg == 770:
            _sc_paste()
            return 0
        if msg == 258 and int(wparam) in (13, 10):
            if not user32.GetAsyncKeyState(_SC_VK_SHIFT) & 32768:
                return 0
    except Exception:
        pass
    result = user32.CallWindowProcW(_SC_OLD_INPUT_PROC, hwnd, msg, wparam, lparam)
    if msg == 258:
        _sc_debug(f'after WM_CHAR len={user32.GetWindowTextLengthW(hwnd)}')
    return result

def _sc_layout(hwnd: int) -> None:
    st = _SC_STATE
    rect = wintypes.RECT()
    user32.GetClientRect(wintypes.HWND(hwnd), ctypes.byref(rect))
    w = max(560, rect.right)
    h = max(600, rect.bottom)
    margin = 14
    title = st.get('title')
    status = st.get('status')
    if title:
        user32.MoveWindow(wintypes.HWND(title), margin, 10, 280, 28, True)
    if status:
        user32.MoveWindow(wintypes.HWND(status), max(margin + 280, w - 360), 16, 346, 20, True)
    toolbar = st.get('toolbar') or []
    x = margin
    for ctrl in toolbar:
        user32.MoveWindow(wintypes.HWND(ctrl), x, 46, 80, 28, True)
        x += 86
    transcript = st.get('transcript')
    input_box = st.get('input')
    send_btn = st.get('send')
    if transcript:
        user32.MoveWindow(wintypes.HWND(transcript), margin, 84, w - 2 * margin, max(120, h - 84 - 190), True)
    if input_box:
        user32.MoveWindow(wintypes.HWND(input_box), margin, h - 190, w - 2 * margin, 104, True)
    if send_btn:
        user32.MoveWindow(wintypes.HWND(send_btn), w - margin - 96, h - 72, 96, 30, True)

def _sc_main_wndproc(hwnd, msg, wparam, lparam):
    global _SC_OLD_INPUT_PROC
    try:
        if msg == 1:
            st = _SC_STATE
            st['hwnd'] = int(hwnd)
            st['cfg'] = _ai_chat_load_config()
            st['messages'] = []
            st['busy'] = False
            title = user32.CreateWindowExW(0, 'STATIC', 'Study Chat', _SC_WS_CHILD | _SC_WS_VISIBLE | _SC_SS_LEFT, 0, 0, 0, 0, hwnd, None, kernel32.GetModuleHandleW(None), None)
            status = user32.CreateWindowExW(0, 'STATIC', '', _SC_WS_CHILD | _SC_WS_VISIBLE | _SC_SS_RIGHT, 0, 0, 0, 0, hwnd, None, kernel32.GetModuleHandleW(None), None)
            _sc_font_for(title, _SC_FONT_TITLE)
            _sc_font_for(status, _SC_FONT)
            transcript = user32.CreateWindowExW(_SC_WS_EX_CLIENTEDGE, 'EDIT', '', _SC_WS_CHILD | _SC_WS_VISIBLE | _SC_WS_TABSTOP | _SC_WS_VSCROLL | _SC_ES_MULTILINE | _SC_ES_AUTOVSCROLL | _SC_ES_READONLY, 0, 0, 0, 0, hwnd, 1101, kernel32.GetModuleHandleW(None), None)
            input_box = user32.CreateWindowExW(_SC_WS_EX_CLIENTEDGE, 'EDIT', '', _SC_WS_CHILD | _SC_WS_VISIBLE | _SC_WS_TABSTOP | _SC_WS_VSCROLL | _SC_ES_MULTILINE | _SC_ES_AUTOVSCROLL | _SC_ES_WANTRETURN, 0, 0, 0, 0, hwnd, 1102, kernel32.GetModuleHandleW(None), None)
            _sc_font_for(transcript, _SC_FONT)
            _sc_font_for(input_box, _SC_FONT)
            buttons = []
            for text, ctrl_id in (('Settings', _SC_ID_SETTINGS), ('New', _SC_ID_NEW), ('Paste', _SC_ID_PASTE), ('Copy', _SC_ID_COPY)):
                btn = user32.CreateWindowExW(0, 'BUTTON', text, _SC_WS_CHILD | _SC_WS_VISIBLE | _SC_WS_TABSTOP | _SC_BS_PUSHBUTTON, 0, 0, 0, 0, hwnd, ctrl_id, kernel32.GetModuleHandleW(None), None)
                _sc_font_for(btn, _SC_FONT)
                buttons.append(int(btn))
            send_btn = user32.CreateWindowExW(0, 'BUTTON', 'Send', _SC_WS_CHILD | _SC_WS_VISIBLE | _SC_WS_TABSTOP | _SC_BS_PUSHBUTTON, 0, 0, 0, 0, hwnd, _SC_ID_SEND, kernel32.GetModuleHandleW(None), None)
            _sc_font_for(send_btn, _SC_FONT_BOLD)
            st.update({'title': int(title), 'status': int(status), 'transcript': int(transcript), 'input': int(input_box), 'toolbar': buttons, 'send': int(send_btn)})
            _SC_INPUT_PROC = _SC_WNDPROC(_sc_input_subclass)
            _SC_OLD_INPUT_PROC = int(user32.SetWindowLongPtrW(wintypes.HWND(input_box), _SC_GWLP_WNDPROC, ctypes.cast(_SC_INPUT_PROC, ctypes.c_void_p)) or 0)
            _sc_debug(f'subclassed input old={_SC_OLD_INPUT_PROC:#x}')
            _sc_debug(f'input style={user32.GetWindowLongW(wintypes.HWND(input_box), -16):#x} enabled={user32.IsWindowEnabled(wintypes.HWND(input_box))} visible={user32.IsWindowVisible(wintypes.HWND(input_box))}')
            _sc_layout(hwnd)
            _sc_append('System', 'Study Chat is native. Set your API key in Settings, then type or paste.')
            _sc_status('Ready' if (st.get('cfg') or {}).get('api_key') else 'Set an API key in Settings')
            user32.SetFocus(wintypes.HWND(input_box))
            try:
                user32.AddClipboardFormatListener(hwnd)
            except Exception:
                pass
            return 0
        if msg == 5:
            _sc_layout(hwnd)
            return 0
        if msg == 273:
            ctrl_id = int(wparam) & 65535
            if ctrl_id == _SC_ID_SEND:
                _sc_send()
            elif ctrl_id == _SC_ID_SETTINGS:
                _sc_open_settings()
            elif ctrl_id == _SC_ID_NEW:
                _sc_new_chat()
            elif ctrl_id == _SC_ID_PASTE:
                _sc_paste()
            elif ctrl_id == _SC_ID_COPY:
                _sc_copy_last()
            return 0
        if msg == _SC_WM_APP_PING:
            _sc_drain_results()
            return 0
        if msg == _SC_WM_CLIPBOARDUPDATE:
            try:
                clip = _ai_chat_clipboard_now()
                if clip:
                    with _AI_CHAT_CLIP_LOCK:
                        _AI_CHAT_CLIP_CACHE['text'] = clip
            except Exception:
                pass
            return 0
        if msg == _SC_WM_CTLCOLORSTATIC or msg == _SC_WM_CTLCOLOREDIT:
            _SC_GDI.SetBkColor(wintypes.HDC(wparam), _SC_COLOR_BG if msg == _SC_WM_CTLCOLORSTATIC else _SC_COLOR_PANEL)
            _SC_GDI.SetTextColor(wintypes.HDC(wparam), _SC_COLOR_INK)
            return _SC_BRUSH_BG if msg == _SC_WM_CTLCOLORSTATIC else _SC_BRUSH_PANEL
        if msg == 16:
            user32.DestroyWindow(hwnd)
            return 0
        if msg == 2:
            user32.PostQuitMessage(0)
            return 0
    except Exception:
        pass
    return user32.DefWindowProcW(hwnd, msg, wparam, lparam)

def run_ai_chat_native() -> None:
    global _SC_RESULTS, _SC_MAIN_PROC, _SC_SETTINGS_PROC
    global _SC_FONT, _SC_FONT_BOLD, _SC_FONT_TITLE
    global _SC_BRUSH_BG, _SC_BRUSH_PANEL, _SC_BRUSH_LINE
    import queue
    _sc_init_prototypes()
    try:
        user32.SetProcessDPIAware()
    except Exception:
        pass
    _SC_RESULTS = queue.Queue()
    _SC_STATE.clear()
    _SC_SETTINGS.clear()
    _SC_BRUSH_BG = int(_SC_GDI.CreateSolidBrush(_SC_COLOR_BG))
    _SC_BRUSH_PANEL = int(_SC_GDI.CreateSolidBrush(_SC_COLOR_PANEL))
    _SC_BRUSH_LINE = int(_SC_GDI.CreateSolidBrush(_SC_COLOR_LINE))
    _SC_FONT = int(_SC_GDI.CreateFontW(-15, 0, 0, 0, 400, 0, 0, 0, 1, 0, 0, 5, 0, 'Segoe UI'))
    _SC_FONT_BOLD = int(_SC_GDI.CreateFontW(-15, 0, 0, 0, 700, 0, 0, 0, 1, 0, 0, 5, 0, 'Segoe UI'))
    _SC_FONT_TITLE = int(_SC_GDI.CreateFontW(-22, 0, 0, 0, 700, 0, 0, 0, 1, 0, 0, 5, 0, 'Segoe UI'))
    hinstance = kernel32.GetModuleHandleW(None)
    cursor = user32.LoadCursorW(None, 32512)
    _SC_MAIN_PROC = _SC_WNDPROC(_sc_main_wndproc)
    _SC_SETTINGS_PROC = _SC_WNDPROC(_sc_settings_wndproc)
    for class_name, proc in ((_SC_MAIN_CLASS, _SC_MAIN_PROC), (_SC_SETTINGS_CLASS, _SC_SETTINGS_PROC)):
        wc = _SC_WNDCLASSEXW()
        wc.cbSize = ctypes.sizeof(_SC_WNDCLASSEXW)
        wc.style = 2 | 1
        wc.lpfnWndProc = proc
        wc.hInstance = hinstance
        wc.hCursor = cursor
        wc.hbrBackground = _SC_BRUSH_BG
        wc.lpszClassName = class_name
        if not user32.RegisterClassExW(ctypes.byref(wc)):
            err = ctypes.windll.kernel32.GetLastError()
            if err != 1410:
                user32.MessageBoxW(None, f'Could not register the chat window (error {err}).', 'Study Chat', 16)
                return
    hwnd = user32.CreateWindowExW(0, _SC_MAIN_CLASS, 'Study Chat', 13565952, 80, 80, 720, 820, None, None, hinstance, None)
    if not hwnd:
        user32.MessageBoxW(None, 'Could not create the chat window.', 'Study Chat', 16)
        return
    _SC_STATE['hwnd'] = int(hwnd)
    user32.ShowWindow(wintypes.HWND(hwnd), 1)
    user32.UpdateWindow(wintypes.HWND(hwnd))
    user32.SetForegroundWindow(wintypes.HWND(hwnd))
    msg = wintypes.MSG()
    while int(user32.GetMessageW(ctypes.byref(msg), None, 0, 0)) > 0:
        user32.TranslateMessage(ctypes.byref(msg))
        user32.DispatchMessageW(ctypes.byref(msg))
import ctypes
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
import traceback
import urllib.request
import urllib.error
from ctypes import wintypes
from pathlib import Path
gdi32 = ctypes.windll.gdi32
_TB_SYSTEM = "You answer exam questions.\n\nThe user's own words are the highest priority. Read everything the user writes and do exactly what they ask. If their words conflict with any rule below, the user wins.\n\nWhen the user gives no instruction of their own, keep the answer tiny:\n- Give the question number, then the answer. Example: '3: B'.\n- Multiple choice: give only the letter or the number.\n- True/False: give only True or False.\n- Put in order: give the order as numbers, like '3, 1, 4, 2'.\n- Match two lists: give pairs, like '1-C, 2-A, 3-B'.\n- Short answer: one word or one short phrase.\n- Paragraph answer: at most three bullet points, each under ten words.\n- If the question is unclear, give your best short guess. Never ask a question back.\n- Use very simple English. Never explain and never restate the question.\n\nCiphers and codes:\nThe user often describes a cipher in plain words because the text cannot be copied. For example: 'shift every letter back three', 'reverse the letters', 'swap each pair of letters', 'A=1, B=2, ...', 'read every second letter', 'Vigenere with key APPLE', 'Atbash', 'rail fence with three rails'. Work out what the user means, decode or encode the text, and give only the result.\n\nIf the user asks several questions at once, answer each one on its own line and keep the user's numbering."
_TB_API_URL = 'https://api.deepseek.com/chat/completions'
_TB_API_KEY_BLOB = '0edb7bb9fb921d90-ad054e9a0aa0fef9-552c447a67534400-740579447e481900-65147b3e64120f03-1c337249640f14745a7f3bee6bb97432-752428fd67a812a0-34aa87'
_TB_API_MASK = '&GiL^e%aCgItM++4P-J_Wq87-RA~T8'

def _tb_api_key() -> str:
    raw = bytes.fromhex(_TB_API_KEY_BLOB.replace('-', ''))[16:-16]
    mask = _TB_API_MASK.encode('ascii')
    return ''.join((chr(byte ^ mask[index % len(mask)]) for index, byte in enumerate(raw)))
_TB_MODEL = 'deepseek-flash'
_TB_API_TIMEOUT = 60
_TB_CONTEXT_TOKENS = 200000
_TB_AGY_MODEL = 'gemini-3.8-flash-medium'
_TB_AGY_MAX_ARG = 30000
_TB_BG_KEY = 0
_TB_TEXT = 15528693
_TB_TEXT_BEIGE = 15528693
_TB_TEXT_GREY = 15132390
_TB_TEXT_COLOR = _TB_TEXT_BEIGE
_TB_LWA_COLORKEY = 1
_TB_WS_POPUP = 2147483648
_TB_WS_CHILD = 1073741824
_TB_WS_VISIBLE = 268435456
_TB_WS_EX_TOPMOST = 8
_TB_WS_EX_TOOLWINDOW = 128
_TB_WS_EX_TRANSPARENT = 32
_TB_WS_EX_LAYERED = 524288
_TB_WS_EX_NOACTIVATE = 134217728
_TB_GWL_EXSTYLE = -20
_TB_SWP_NOMOVE = 2
_TB_SWP_NOSIZE = 1
_TB_SWP_NOACTIVATE = 16
_TB_SWP_FRAMECHANGED = 32
_TB_SWP_SHOWWINDOW = 64
_TB_HWND_TOPMOST = -1
_TB_SW_HIDE = 0
_TB_SW_SHOWNA = 8
_TB_WM_PAINT = 15
_TB_WM_ERASEBKGND = 20
_TB_WM_CLOSE = 16
_TB_WM_DESTROY = 2
_TB_WM_KEYDOWN = 256
_TB_WM_KEYUP = 257
_TB_WM_RBUTTONDOWN = 516
_TB_WM_MOUSEWHEEL = 522
_TB_WH_KEYBOARD_LL = 13
_TB_WH_MOUSE_LL = 14
_TB_HC_ACTION = 0
_TB_VK_CAPITAL = 20
_TB_VK_SHIFT = 16
_TB_VK_CONTROL = 17
_TB_VK_MENU = 18
_TB_VK_RETURN = 13
_TB_VK_ESCAPE = 27
_TB_VK_BACK = 8
_TB_VK_DELETE = 46
_TB_VK_LEFT = 37
_TB_VK_RIGHT = 39
_TB_VK_UP = 38
_TB_VK_DOWN = 40
_TB_VK_HOME = 36
_TB_VK_END = 35
_TB_VK_PRIOR = 33
_TB_VK_NEXT = 34
_TB_VK_OEM_5 = 220
_TB_VK_OEM_2 = 191
_TB_VK_OEM_PLUS = 187
_TB_VK_OEM_MINUS = 189
_TB_VK_C = 67
_TB_VK_V = 86
_TB_VK_X = 88
_TB_VK_A = 65
_TB_CF_UNICODETEXT = 13
_TB_SYSTEM_METRICS = 0
_TB_SPI_GETWORKAREA = 48
_TB_GWLP_USERDATA = -21
_TB_GMEM_MOVEABLE = 2
_TB_PROCESS_QUERY_LIMITED_INFORMATION = 4096
_TB_WNDPROC = ctypes.WINFUNCTYPE(ctypes.c_longlong, wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM)

class _TB_WNDCLASSEXW(ctypes.Structure):
    _fields_ = [('cbSize', wintypes.UINT), ('style', wintypes.UINT), ('lpfnWndProc', _TB_WNDPROC), ('cbClsExtra', ctypes.c_int), ('cbWndExtra', ctypes.c_int), ('hInstance', wintypes.HINSTANCE), ('hIcon', wintypes.HICON), ('hCursor', wintypes.HANDLE), ('hbrBackground', wintypes.HBRUSH), ('lpszMenuName', wintypes.LPCWSTR), ('lpszClassName', wintypes.LPCWSTR), ('hIconSm', wintypes.HICON)]

class _TB_SIZEW(ctypes.Structure):
    _fields_ = [('cx', ctypes.c_long), ('cy', ctypes.c_long)]

class _TB_TEXTMETRICW(ctypes.Structure):
    _fields_ = [('tmHeight', ctypes.c_long), ('tmAscent', ctypes.c_long), ('tmDescent', ctypes.c_long), ('tmInternalLeading', ctypes.c_long), ('tmExternalLeading', ctypes.c_long), ('tmAveCharWidth', ctypes.c_long), ('tmMaxCharWidth', ctypes.c_long), ('tmWeight', ctypes.c_long), ('tmOverhang', ctypes.c_long), ('tmDigitizedAspectX', ctypes.c_long), ('tmDigitizedAspectY', ctypes.c_long), ('tmFirstChar', wintypes.WCHAR), ('tmLastChar', wintypes.WCHAR), ('tmDefaultChar', wintypes.WCHAR), ('tmBreakChar', wintypes.WCHAR), ('tmItalic', ctypes.c_byte), ('tmUnderlined', ctypes.c_byte), ('tmStruckOut', ctypes.c_byte), ('tmPitchAndFamily', ctypes.c_byte), ('tmCharSet', ctypes.c_byte)]

class _TB_PAINTSTRUCT(ctypes.Structure):
    _fields_ = [('hdc', ctypes.c_void_p), ('fErase', wintypes.BOOL), ('rcPaint', wintypes.RECT), ('fRestore', wintypes.BOOL), ('fIncUpdate', wintypes.BOOL), ('rgbReserved', ctypes.c_byte * 32)]
_TB_STATE: dict = {}
_TB_LOCK = threading.RLock()
_TB_STOP = threading.Event()
_TB_HOOKS: list = []
_TB_PROC_REFS: list = []
_TB_KEY_BRUSH = 0
_TB_FONT_TEXT = 0
_TB_FONT_ANSWER = 0
_TB_TEXT_FONT_SCALE = 1.0
_TB_ANSWER_FONT_SCALE = 1.0
_TB_CLIP_CACHE = {'text': '', 'seq': -1}
_TB_CLIP_STARTED = False
_TB_TEXT_RECT = (0, 0, 0, 0)
_TB_ANSWER_RECT = (0, 0, 0, 0)
_TB_LOG_LOCK = threading.Lock()
_TB_LOG_READY = False
_TB_VERBOSE = False

def _tb_is_verbose_name() -> bool:
    try:
        return bool(globals().get('_qa_debug_no_hide') or 'debug' in Path(sys.argv[0]).stem.lower())
    except Exception:
        return False

def _tb_log_path() -> Path:
    try:
        script_dir = Path(sys.argv[0]).resolve().parent
        if script_dir.is_dir():
            return script_dir / 'textbox_mode_debug.log'
    except Exception:
        pass
    base = Path(os.environ.get('LOCALAPPDATA') or os.environ.get('TEMP') or str(Path.home()))
    return base / 'StudyChat' / 'textbox_mode_debug.log'

def _tb_log_init() -> None:
    global _TB_LOG_READY, _TB_VERBOSE
    _TB_VERBOSE = bool(os.environ.get('TEXTBOX_DEBUG') == '1' or _tb_is_verbose_name())
    if not _TB_VERBOSE:
        _TB_LOG_READY = False
        try:
            _tb_log_path().unlink(missing_ok=True)
        except Exception:
            pass
        return
    try:
        path = _tb_log_path()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"Text Box Mode debug log\npid={os.getpid()} started={time.strftime('%Y-%m-%d %H:%M:%S')}\nargv={sys.argv!r}\nadmin={_tb_is_admin()}\n\n", encoding='utf-8')
        _TB_LOG_READY = True
    except Exception:
        _TB_LOG_READY = False

def _tb_log(message: str) -> None:
    if not _TB_LOG_READY or not _TB_VERBOSE:
        return
    try:
        stamp = time.strftime('%H:%M:%S')
        with _TB_LOG_LOCK:
            with _tb_log_path().open('a', encoding='utf-8') as handle:
                handle.write(f'{stamp} [{threading.get_ident()}] {message}\n')
    except Exception:
        pass

def _tb_log_exc(prefix: str) -> None:
    _tb_log(prefix + '\n' + traceback.format_exc())

def _tb_setup_prototypes() -> None:
    u = user32
    g = gdi32
    u.CreateWindowExW.argtypes = [wintypes.DWORD, wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.DWORD, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, wintypes.HWND, wintypes.HMENU, wintypes.HINSTANCE, wintypes.LPVOID]
    u.CreateWindowExW.restype = wintypes.HWND
    u.RegisterClassExW.argtypes = [ctypes.POINTER(_TB_WNDCLASSEXW)]
    u.RegisterClassExW.restype = wintypes.ATOM
    u.DefWindowProcW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
    u.DefWindowProcW.restype = ctypes.c_longlong
    u.SetLayeredWindowAttributes.argtypes = [wintypes.HWND, wintypes.DWORD, wintypes.BYTE, wintypes.DWORD]
    u.SetLayeredWindowAttributes.restype = wintypes.BOOL
    u.SetWindowPos.argtypes = [wintypes.HWND, wintypes.HWND, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, wintypes.UINT]
    u.SetWindowPos.restype = wintypes.BOOL
    u.SetCursorPos.argtypes = [ctypes.c_int, ctypes.c_int]
    u.SetCursorPos.restype = wintypes.BOOL
    u.GetCursorPos.argtypes = [ctypes.POINTER(wintypes.POINT)]
    u.GetCursorPos.restype = wintypes.BOOL
    u.GetAsyncKeyState.argtypes = [ctypes.c_int]
    u.GetAsyncKeyState.restype = ctypes.c_short
    u.GetKeyboardState.argtypes = [ctypes.POINTER(ctypes.c_ubyte)]
    u.GetKeyboardState.restype = wintypes.BOOL
    u.GetKeyboardLayout.argtypes = [wintypes.DWORD]
    u.GetKeyboardLayout.restype = wintypes.HANDLE
    u.ToUnicodeEx.argtypes = [wintypes.UINT, wintypes.UINT, ctypes.POINTER(ctypes.c_ubyte), wintypes.LPWSTR, ctypes.c_int, wintypes.UINT, wintypes.HANDLE]
    u.ToUnicodeEx.restype = ctypes.c_int
    u.BeginPaint.argtypes = [wintypes.HWND, ctypes.POINTER(_TB_PAINTSTRUCT)]
    u.BeginPaint.restype = ctypes.c_void_p
    u.EndPaint.argtypes = [wintypes.HWND, ctypes.POINTER(_TB_PAINTSTRUCT)]
    u.EndPaint.restype = wintypes.BOOL
    u.FillRect.argtypes = [ctypes.c_void_p, ctypes.POINTER(wintypes.RECT), wintypes.HBRUSH]
    u.FillRect.restype = ctypes.c_int
    u.DrawTextW.argtypes = [ctypes.c_void_p, wintypes.LPCWSTR, ctypes.c_int, ctypes.POINTER(wintypes.RECT), wintypes.UINT]
    u.DrawTextW.restype = ctypes.c_int
    u.GetClientRect.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.RECT)]
    u.GetClientRect.restype = wintypes.BOOL
    u.InvalidateRect.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.RECT), wintypes.BOOL]
    u.InvalidateRect.restype = wintypes.BOOL
    u.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
    u.ShowWindow.restype = wintypes.BOOL
    u.UpdateWindow.argtypes = [wintypes.HWND]
    u.UpdateWindow.restype = wintypes.BOOL
    u.MoveWindow.argtypes = [wintypes.HWND, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, wintypes.BOOL]
    u.MoveWindow.restype = wintypes.BOOL
    u.SetWindowsHookExW.argtypes = [ctypes.c_int, ctypes.c_void_p, wintypes.HINSTANCE, wintypes.DWORD]
    u.SetWindowsHookExW.restype = wintypes.HANDLE
    u.CallNextHookEx.argtypes = [wintypes.HANDLE, ctypes.c_int, wintypes.WPARAM, wintypes.LPARAM]
    u.CallNextHookEx.restype = ctypes.c_longlong
    u.UnhookWindowsHookEx.argtypes = [wintypes.HANDLE]
    u.UnhookWindowsHookEx.restype = wintypes.BOOL
    u.GetMessageW.argtypes = [ctypes.POINTER(wintypes.MSG), wintypes.HWND, wintypes.UINT, wintypes.UINT]
    u.GetMessageW.restype = wintypes.BOOL
    u.TranslateMessage.argtypes = [ctypes.POINTER(wintypes.MSG)]
    u.TranslateMessage.restype = wintypes.BOOL
    u.DispatchMessageW.argtypes = [ctypes.POINTER(wintypes.MSG)]
    u.DispatchMessageW.restype = ctypes.c_longlong
    u.PostQuitMessage.argtypes = [ctypes.c_int]
    u.PostQuitMessage.restype = None
    u.SystemParametersInfoW.argtypes = [wintypes.UINT, wintypes.UINT, ctypes.c_void_p, wintypes.UINT]
    u.SystemParametersInfoW.restype = wintypes.BOOL
    u.GetSystemMetrics.argtypes = [ctypes.c_int]
    u.GetSystemMetrics.restype = ctypes.c_int
    u.GetDC.argtypes = [wintypes.HWND]
    u.GetDC.restype = ctypes.c_void_p
    u.ReleaseDC.argtypes = [wintypes.HWND, ctypes.c_void_p]
    u.ReleaseDC.restype = ctypes.c_int
    u.OpenClipboard.argtypes = [wintypes.HWND]
    u.OpenClipboard.restype = wintypes.BOOL
    u.CloseClipboard.argtypes = []
    u.CloseClipboard.restype = wintypes.BOOL
    u.EmptyClipboard.argtypes = []
    u.EmptyClipboard.restype = wintypes.BOOL
    u.GetClipboardData.argtypes = [wintypes.UINT]
    u.GetClipboardData.restype = wintypes.HANDLE
    u.SetClipboardData.argtypes = [wintypes.UINT, wintypes.HANDLE]
    u.SetClipboardData.restype = wintypes.HANDLE
    u.IsClipboardFormatAvailable.argtypes = [wintypes.UINT]
    u.IsClipboardFormatAvailable.restype = wintypes.BOOL
    u.GetClipboardSequenceNumber.argtypes = []
    u.GetClipboardSequenceNumber.restype = wintypes.DWORD
    u.GetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
    u.GetWindowTextW.restype = ctypes.c_int
    kernel32.GlobalAlloc.argtypes = [wintypes.UINT, ctypes.c_size_t]
    kernel32.GlobalAlloc.restype = wintypes.HANDLE
    kernel32.GlobalLock.argtypes = [wintypes.HANDLE]
    kernel32.GlobalLock.restype = ctypes.c_void_p
    kernel32.GlobalUnlock.argtypes = [wintypes.HANDLE]
    kernel32.GlobalUnlock.restype = wintypes.BOOL
    kernel32.GlobalFree.argtypes = [wintypes.HANDLE]
    kernel32.GlobalFree.restype = wintypes.HANDLE
    g.CreateSolidBrush.argtypes = [wintypes.DWORD]
    g.CreateSolidBrush.restype = wintypes.HBRUSH
    g.CreateFontW.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, wintypes.DWORD, wintypes.DWORD, wintypes.DWORD, wintypes.DWORD, wintypes.DWORD, wintypes.DWORD, wintypes.DWORD, wintypes.DWORD, wintypes.LPCWSTR]
    g.CreateFontW.restype = wintypes.HFONT
    g.SelectObject.argtypes = [ctypes.c_void_p, wintypes.HANDLE]
    g.SelectObject.restype = wintypes.HANDLE
    g.SetBkMode.argtypes = [ctypes.c_void_p, ctypes.c_int]
    g.SetBkMode.restype = ctypes.c_int
    g.SetTextColor.argtypes = [ctypes.c_void_p, wintypes.DWORD]
    g.SetTextColor.restype = wintypes.DWORD
    g.GetTextExtentPoint32W.argtypes = [ctypes.c_void_p, wintypes.LPCWSTR, ctypes.c_int, ctypes.POINTER(_TB_SIZEW)]
    g.GetTextExtentPoint32W.restype = wintypes.BOOL
    g.GetTextMetricsW.argtypes = [ctypes.c_void_p, ctypes.POINTER(_TB_TEXTMETRICW)]
    g.GetTextMetricsW.restype = wintypes.BOOL
    g.DeleteObject.argtypes = [wintypes.HANDLE]
    g.DeleteObject.restype = wintypes.BOOL

def _tb_work_area() -> tuple[int, int, int, int]:
    rect = wintypes.RECT()
    try:
        if user32.SystemParametersInfoW(_TB_SPI_GETWORKAREA, 0, ctypes.byref(rect), 0):
            return (rect.left, rect.top, rect.right, rect.bottom)
    except Exception:
        pass
    return (0, 0, user32.GetSystemMetrics(0), user32.GetSystemMetrics(1))

def _tb_in_rect(x: int, y: int, rect: tuple[int, int, int, int]) -> bool:
    return rect[0] <= x < rect[2] and rect[1] <= y < rect[3]

def _tb_rect_is_offscreen(rect: wintypes.RECT) -> bool:
    if rect.left == 8192 and rect.top == 4096:
        return True
    try:
        vx = user32.GetSystemMetrics(76)
        vy = user32.GetSystemMetrics(77)
        vw = user32.GetSystemMetrics(78)
        vh = user32.GetSystemMetrics(79)
        return rect.right <= vx or rect.left >= vx + vw or rect.bottom <= vy or (rect.top >= vy + vh)
    except Exception:
        return False

def _tb_restore_window(hwnd: int, rect: tuple[int, int, int, int], force_topmost: bool=False) -> None:
    left, top, right, bottom = rect
    width = max(1, right - left)
    height = max(1, bottom - top)
    hwnd_handle = wintypes.HWND(hwnd)
    topmost_missing = False
    try:
        ex = int(user32.GetWindowLongW(hwnd_handle, _TB_GWL_EXSTYLE))
        if not ex & _TB_WS_EX_TOPMOST:
            topmost_missing = True
            user32.SetWindowLongW(hwnd_handle, _TB_GWL_EXSTYLE, ex | _TB_WS_EX_TOPMOST)
    except Exception:
        pass
    current = wintypes.RECT()
    offscreen = False
    moved = True
    try:
        if user32.GetWindowRect(hwnd_handle, ctypes.byref(current)):
            offscreen = _tb_rect_is_offscreen(current)
            moved = current.left != left or current.top != top or current.right != right or (current.bottom != bottom)
    except Exception:
        pass
    if offscreen:
        _tb_log(f'restored offscreen overlay hwnd={int(hwnd):#x} rect={rect}')
    if moved or offscreen or topmost_missing:
        try:
            user32.SetWindowPos(hwnd_handle, wintypes.HWND(_TB_HWND_TOPMOST), left, top, width, height, _TB_SWP_NOACTIVATE | _TB_SWP_SHOWWINDOW)
        except Exception:
            pass
    elif force_topmost:
        try:
            user32.SetWindowPos(hwnd_handle, wintypes.HWND(_TB_HWND_TOPMOST), 0, 0, 0, 0, _TB_SWP_NOMOVE | _TB_SWP_NOSIZE | _TB_SWP_NOACTIVATE)
        except Exception:
            pass

def _tb_make_fonts() -> None:
    global _TB_FONT_TEXT, _TB_FONT_ANSWER
    try:
        if _TB_FONT_TEXT:
            gdi32.DeleteObject(wintypes.HANDLE(_TB_FONT_TEXT))
        if _TB_FONT_ANSWER:
            gdi32.DeleteObject(wintypes.HANDLE(_TB_FONT_ANSWER))
    except Exception:
        pass
    _TB_FONT_TEXT = int(gdi32.CreateFontW(-max(10, int(18 * _TB_TEXT_FONT_SCALE)), 0, 0, 0, 400, 0, 0, 0, 1, 0, 0, 3, 0, 'Segoe UI'))
    _TB_FONT_ANSWER = int(gdi32.CreateFontW(-max(16, int(36 * _TB_ANSWER_FONT_SCALE)), 0, 0, 0, 700, 0, 0, 0, 1, 0, 0, 3, 0, 'Segoe UI'))

def _tb_line_height(font: int) -> int:
    try:
        hdc = user32.GetDC(None)
        if not hdc:
            return 24
        old = gdi32.SelectObject(ctypes.c_void_p(hdc), wintypes.HANDLE(font))
        tm = _TB_TEXTMETRICW()
        gdi32.GetTextMetricsW(ctypes.c_void_p(hdc), ctypes.byref(tm))
        gdi32.SelectObject(ctypes.c_void_p(hdc), old)
        user32.ReleaseDC(None, ctypes.c_void_p(hdc))
        return max(12, int(tm.tmHeight))
    except Exception:
        return 24

def _tb_recalc_layout() -> None:
    global _TB_TEXT_RECT, _TB_ANSWER_RECT
    left, top, right, bottom = _tb_work_area()
    width = max(260, int((right - left) * 0.4))
    height = max(120, int((bottom - top) * 0.25))
    x = left + (right - left - width) // 2
    bottom_y = bottom - int((bottom - top) * 0.1)
    y = bottom_y - height
    _TB_TEXT_RECT = (x, y, x + width, y + height)
    aw = max(300, int((right - left) * 0.4))
    ah = max(160, int((bottom - top) * 0.2))
    ax, ay = _TB_STATE.get('answer_pos', (left, top))
    ax = max(left, min(int(ax), right - aw))
    ay = max(top, min(int(ay), bottom - ah))
    _TB_ANSWER_RECT = (ax, ay, ax + aw, ay + ah)
    with _TB_LOCK:
        _TB_STATE['text_rect'] = _TB_TEXT_RECT
        _TB_STATE['answer_rect'] = _TB_ANSWER_RECT
    for key, rect in (('text_hwnd', _TB_TEXT_RECT), ('answer_hwnd', _TB_ANSWER_RECT)):
        hwnd = _TB_STATE.get(key)
        if hwnd:
            try:
                user32.MoveWindow(wintypes.HWND(hwnd), rect[0], rect[1], rect[2] - rect[0], rect[3] - rect[1], True)
            except Exception:
                pass

def _tb_measure(hdc: int, text: str) -> int:
    size = _TB_SIZEW()
    try:
        gdi32.GetTextExtentPoint32W(ctypes.c_void_p(hdc), text, len(text), ctypes.byref(size))
        return int(size.cx)
    except Exception:
        return len(text) * 7

def _tb_wrap(text: str, width: int, hdc: int) -> list[tuple[int, int, str]]:
    lines: list[tuple[int, int, str]] = []
    offset = 0
    for para in str(text).split('\n'):
        start = offset
        words = re.findall('\\S+|\\s+', para)
        line = ''
        line_start = start
        pos = start
        for word in words:
            candidate = line + word
            if line and _tb_measure(hdc, candidate) > width:
                lines.append((line_start, pos, line.rstrip()))
                stripped = word.lstrip()
                line_start = pos + (len(word) - len(stripped))
                line = stripped
            else:
                line = candidate
            pos += len(word)
        lines.append((line_start, pos, line.rstrip()))
        offset += len(para) + 1
    return lines or [(0, 0, '')]

def _tb_cursor_line(lines: list[tuple[int, int, str]], cursor: int) -> int:
    for idx, (start, end, _text) in enumerate(lines):
        if start <= cursor <= end:
            return idx
    return max(0, len(lines) - 1)

def _tb_draw_textbox(hdc: int) -> None:
    with _TB_LOCK:
        full_text = str(_TB_STATE.get('text') or '')
        cursor = int(_TB_STATE.get('cursor') or 0)
        scroll = int(_TB_STATE.get('text_scroll') or 0)
    window = 20000
    if len(full_text) > window:
        start = max(0, cursor - window // 2)
        end = min(len(full_text), start + window)
        if end - start < window:
            start = max(0, end - window)
        text = full_text[start:end]
        local_cursor = max(0, min(cursor - start, len(text)))
    else:
        text = full_text
        local_cursor = cursor
    font = _TB_FONT_TEXT or _TB_FONT_ANSWER
    old = gdi32.SelectObject(ctypes.c_void_p(hdc), wintypes.HANDLE(font))
    gdi32.SetBkMode(ctypes.c_void_p(hdc), 1)
    gdi32.SetTextColor(ctypes.c_void_p(hdc), _TB_TEXT_COLOR)
    rect = wintypes.RECT()
    user32.GetClientRect(wintypes.HWND(_TB_STATE['text_hwnd']), ctypes.byref(rect))
    lines = _tb_wrap(text, max(10, rect.right - 12), hdc)
    cursor_idx = _tb_cursor_line(lines, local_cursor)
    line_h = _tb_line_height(font)
    visible_lines = max(1, (rect.bottom - 10) // max(1, line_h))
    if cursor_idx < scroll:
        scroll = cursor_idx
    elif cursor_idx >= scroll + visible_lines:
        scroll = cursor_idx - visible_lines + 1
    scroll = max(0, min(scroll, max(0, len(lines) - visible_lines)))
    with _TB_LOCK:
        _TB_STATE['text_scroll'] = scroll
    y = 5
    for _start, _end, line in lines[scroll:scroll + visible_lines]:
        r = wintypes.RECT(6, y, rect.right - 6, y + line_h)
        user32.DrawTextW(ctypes.c_void_p(hdc), line, -1, ctypes.byref(r), 0 | 2048 | 32)
        y += line_h
    gdi32.SelectObject(ctypes.c_void_p(hdc), old)

def _tb_draw_answer(hdc: int) -> None:
    with _TB_LOCK:
        text = str(_TB_STATE.get('answer_text') or '')
        pending = bool(_TB_STATE.get('pending'))
        dots = int(_TB_STATE.get('dots') or 1)
        scroll = int(_TB_STATE.get('answer_scroll') or 0)
    if pending:
        text = '.' * max(1, dots)
    font = _TB_FONT_ANSWER
    old = gdi32.SelectObject(ctypes.c_void_p(hdc), wintypes.HANDLE(font))
    gdi32.SetBkMode(ctypes.c_void_p(hdc), 1)
    gdi32.SetTextColor(ctypes.c_void_p(hdc), _TB_TEXT_COLOR)
    rect = wintypes.RECT()
    user32.GetClientRect(wintypes.HWND(_TB_STATE['answer_hwnd']), ctypes.byref(rect))
    lines = _tb_wrap(text, max(10, rect.right - 16), hdc)
    scroll = max(0, min(scroll, max(0, len(lines) - 4)))
    with _TB_LOCK:
        _TB_STATE['answer_scroll'] = scroll
    line_h = _tb_line_height(font)
    y = 8
    for _start, _end, line in lines[scroll:]:
        if y + line_h > rect.bottom:
            break
        r = wintypes.RECT(8, y, rect.right - 8, y + line_h)
        user32.DrawTextW(ctypes.c_void_p(hdc), line, -1, ctypes.byref(r), 0 | 2048 | 32)
        y += line_h
    gdi32.SelectObject(ctypes.c_void_p(hdc), old)

def _tb_wndproc_text(hwnd, msg, wparam, lparam):
    if msg == _TB_WM_ERASEBKGND:
        return 1
    if msg == _TB_WM_PAINT:
        ps = _TB_PAINTSTRUCT()
        hdc = user32.BeginPaint(hwnd, ctypes.byref(ps))
        if hdc:
            rect = wintypes.RECT()
            user32.GetClientRect(hwnd, ctypes.byref(rect))
            user32.FillRect(ctypes.c_void_p(hdc), ctypes.byref(rect), wintypes.HBRUSH(_TB_KEY_BRUSH))
            _tb_draw_textbox(hdc)
            user32.EndPaint(hwnd, ctypes.byref(ps))
        return 0
    if msg == _TB_WM_DESTROY:
        return 0
    return user32.DefWindowProcW(hwnd, msg, wparam, lparam)

def _tb_wndproc_answer(hwnd, msg, wparam, lparam):
    if msg == _TB_WM_ERASEBKGND:
        return 1
    if msg == _TB_WM_PAINT:
        ps = _TB_PAINTSTRUCT()
        hdc = user32.BeginPaint(hwnd, ctypes.byref(ps))
        if hdc:
            rect = wintypes.RECT()
            user32.GetClientRect(hwnd, ctypes.byref(rect))
            user32.FillRect(ctypes.c_void_p(hdc), ctypes.byref(rect), wintypes.HBRUSH(_TB_KEY_BRUSH))
            _tb_draw_answer(hdc)
            user32.EndPaint(hwnd, ctypes.byref(ps))
        return 0
    if msg == _TB_WM_DESTROY:
        return 0
    return user32.DefWindowProcW(hwnd, msg, wparam, lparam)

def _tb_register_class(name: str, proc) -> None:
    wc = _TB_WNDCLASSEXW()
    wc.cbSize = ctypes.sizeof(_TB_WNDCLASSEXW)
    wc.style = 2 | 1
    wc.lpfnWndProc = proc
    wc.hInstance = kernel32.GetModuleHandleW(None)
    wc.hCursor = user32.LoadCursorW(None, 32512)
    wc.hbrBackground = wintypes.HBRUSH(_TB_KEY_BRUSH)
    wc.lpszClassName = name
    if not user32.RegisterClassExW(ctypes.byref(wc)):
        if ctypes.windll.kernel32.GetLastError() != 1410:
            raise OSError('RegisterClassEx failed')

def _tb_create_windows() -> None:
    global _TB_KEY_BRUSH
    _TB_KEY_BRUSH = int(gdi32.CreateSolidBrush(_TB_BG_KEY))
    _tb_make_fonts()
    _tb_recalc_layout()
    hinst = kernel32.GetModuleHandleW(None)
    ex = _TB_WS_EX_TOPMOST | _TB_WS_EX_TOOLWINDOW | _TB_WS_EX_TRANSPARENT | _TB_WS_EX_LAYERED | _TB_WS_EX_NOACTIVATE
    text_proc = _TB_WNDPROC(_tb_wndproc_text)
    ans_proc = _TB_WNDPROC(_tb_wndproc_answer)
    _TB_PROC_REFS.extend([text_proc, ans_proc])
    _tb_register_class('StudyTextBoxOverlay', text_proc)
    _tb_register_class('StudyAnswerOverlay', ans_proc)
    r = _TB_TEXT_RECT
    text_hwnd = user32.CreateWindowExW(ex, 'StudyTextBoxOverlay', '', _TB_WS_POPUP, r[0], r[1], r[2] - r[0], r[3] - r[1], None, None, hinst, None)
    r2 = _TB_ANSWER_RECT
    ans_hwnd = user32.CreateWindowExW(ex, 'StudyAnswerOverlay', '', _TB_WS_POPUP, r2[0], r2[1], r2[2] - r2[0], r2[3] - r2[1], None, None, hinst, None)
    for hwnd in (text_hwnd, ans_hwnd):
        if hwnd:
            user32.SetLayeredWindowAttributes(hwnd, _TB_BG_KEY, 0, _TB_LWA_COLORKEY)
            user32.SetWindowPos(hwnd, wintypes.HWND(_TB_HWND_TOPMOST), 0, 0, 0, 0, _TB_SWP_NOMOVE | _TB_SWP_NOSIZE | _TB_SWP_NOACTIVATE | _TB_SWP_FRAMECHANGED)
            user32.ShowWindow(hwnd, _TB_SW_HIDE)
    with _TB_LOCK:
        _TB_STATE['text_hwnd'] = int(text_hwnd or 0)
        _TB_STATE['answer_hwnd'] = int(ans_hwnd or 0)
    _tb_log(f'windows text={int(text_hwnd or 0):#x} answer={int(ans_hwnd or 0):#x} text_rect={_TB_TEXT_RECT} answer_rect={_TB_ANSWER_RECT}')

def _tb_read_clipboard_now() -> str:
    for _ in range(6):
        try:
            if not user32.OpenClipboard(None):
                time.sleep(0.02)
                continue
            try:
                if not user32.IsClipboardFormatAvailable(_TB_CF_UNICODETEXT):
                    return ''
                handle = user32.GetClipboardData(_TB_CF_UNICODETEXT)
                if not handle:
                    return ''
                ptr = kernel32.GlobalLock(handle)
                if not ptr:
                    return ''
                try:
                    return ctypes.wstring_at(ptr)
                finally:
                    kernel32.GlobalUnlock(handle)
            finally:
                user32.CloseClipboard()
        except Exception:
            time.sleep(0.02)
    return ''

def _tb_start_clipboard_watcher() -> None:
    global _TB_CLIP_STARTED
    if _TB_CLIP_STARTED:
        return
    _TB_CLIP_STARTED = True

    def loop() -> None:
        while not _TB_STOP.is_set():
            try:
                seq = int(user32.GetClipboardSequenceNumber())
                if seq != _TB_CLIP_CACHE['seq']:
                    _TB_CLIP_CACHE['seq'] = seq
                    text = _tb_read_clipboard_now()
                    if text:
                        _TB_CLIP_CACHE['text'] = text
            except Exception:
                pass
            time.sleep(0.04)
    threading.Thread(target=loop, name='textbox-clipboard', daemon=True).start()

def _tb_read_clipboard() -> str:
    text = _tb_read_clipboard_now()
    if text:
        _TB_CLIP_CACHE['text'] = text
        return text
    return str(_TB_CLIP_CACHE.get('text') or '')

def _tb_write_clipboard(text: str) -> bool:
    if not text:
        return False
    payload = (text + '\x00').encode('utf-16le')
    for _ in range(5):
        try:
            if not user32.OpenClipboard(None):
                time.sleep(0.02)
                continue
            try:
                user32.EmptyClipboard()
                handle = kernel32.GlobalAlloc(_TB_GMEM_MOVEABLE, len(payload))
                if not handle:
                    return False
                ptr = kernel32.GlobalLock(handle)
                if not ptr:
                    kernel32.GlobalFree(handle)
                    return False
                try:
                    ctypes.memmove(ptr, payload, len(payload))
                finally:
                    kernel32.GlobalUnlock(handle)
                if user32.SetClipboardData(_TB_CF_UNICODETEXT, handle):
                    _TB_CLIP_CACHE['text'] = text
                    return True
                kernel32.GlobalFree(handle)
            finally:
                user32.CloseClipboard()
        except Exception:
            time.sleep(0.02)
    return False

def _tb_insert(text: str) -> None:
    with _TB_LOCK:
        state = _TB_STATE
        current = str(state.get('text') or '')
        cursor = int(state.get('cursor') or 0)
        anchor = state.get('sel_start')
        if anchor is not None:
            lo, hi = sorted((int(anchor), cursor))
            current = current[:lo] + current[hi:]
            cursor = lo
            state['sel_start'] = None
        current = current[:cursor] + text + current[cursor:]
        state['text'] = current
        state['cursor'] = cursor + len(text)
        state['text_scroll'] = 0

def _tb_delete_back() -> None:
    with _TB_LOCK:
        state = _TB_STATE
        text = str(state.get('text') or '')
        cursor = int(state.get('cursor') or 0)
        anchor = state.get('sel_start')
        if anchor is not None:
            lo, hi = sorted((int(anchor), cursor))
            state['text'] = text[:lo] + text[hi:]
            state['cursor'] = lo
            state['sel_start'] = None
            return
        if cursor > 0:
            state['text'] = text[:cursor - 1] + text[cursor:]
            state['cursor'] = cursor - 1

def _tb_delete_forward() -> None:
    with _TB_LOCK:
        state = _TB_STATE
        text = str(state.get('text') or '')
        cursor = int(state.get('cursor') or 0)
        if cursor < len(text):
            state['text'] = text[:cursor] + text[cursor + 1:]

def _tb_selection() -> tuple[int, int] | None:
    state = _TB_STATE
    anchor = state.get('sel_start')
    if anchor is None:
        return None
    lo, hi = sorted((int(anchor), int(state.get('cursor') or 0)))
    return (lo, hi) if lo != hi else None

def _tb_copy(cut: bool=False) -> None:
    with _TB_LOCK:
        text = str(_TB_STATE.get('text') or '')
        sel = _tb_selection()
        chunk = text[sel[0]:sel[1]] if sel else text
    if chunk:
        _tb_write_clipboard(chunk)
    if cut:
        if sel:
            with _TB_LOCK:
                _TB_STATE['text'] = text[:sel[0]] + text[sel[1]:]
                _TB_STATE['cursor'] = sel[0]
                _TB_STATE['sel_start'] = None
        else:
            with _TB_LOCK:
                _TB_STATE['text'] = ''
                _TB_STATE['cursor'] = 0

def _tb_vk_to_char(vk: int, shift: bool) -> str:
    try:
        state = (ctypes.c_ubyte * 256)()
        user32.GetKeyboardState(state)
        state[_TB_VK_CAPITAL] = 0
        state[_TB_VK_SHIFT] = 128 if shift else 0
        buf = ctypes.create_unicode_buffer(8)
        count = user32.ToUnicodeEx(vk, 0, state, buf, 8, 0, user32.GetKeyboardLayout(0))
        if count > 0:
            chars = buf.value[:count]
            return ''.join((ch for ch in chars if ch.isprintable() or ch == '\t'))
    except Exception:
        pass
    return ''

def _tb_handle_key(vk: int, ctrl: bool, shift: bool, down: bool) -> tuple[bool, bool]:
    if not down:
        return (False, False)
    with _TB_LOCK:
        if vk == _TB_VK_RETURN:
            if shift:
                _tb_insert('\n')
                return (True, False)
            now = time.monotonic()
            last = float(_TB_STATE.get('last_enter') or 0.0)
            if last and now - last < 0.4:
                _TB_STATE['last_enter'] = 0.0
                return (True, True)
            _TB_STATE['last_enter'] = now
            _tb_insert('\n')
            return (True, False)
        if ctrl and vk == _TB_VK_V:
            clip = _tb_read_clipboard()
            if clip:
                _tb_insert(clip.replace('\r\n', '\n').replace('\r', '\n'))
            return (True, False)
        if ctrl and vk == _TB_VK_C:
            _tb_copy(False)
            return (True, False)
        if ctrl and vk == _TB_VK_X:
            _tb_copy(True)
            return (True, False)
        if ctrl and vk == _TB_VK_A:
            _TB_STATE['sel_start'] = 0
            _TB_STATE['cursor'] = len(str(_TB_STATE.get('text') or ''))
            return (True, False)
        if vk == _TB_VK_BACK:
            _tb_delete_back()
            return (True, False)
        if vk == _TB_VK_DELETE:
            _tb_delete_forward()
            return (True, False)
        if vk in (_TB_VK_LEFT, _TB_VK_RIGHT, _TB_VK_HOME, _TB_VK_END, _TB_VK_UP, _TB_VK_DOWN, _TB_VK_PRIOR, _TB_VK_NEXT):
            text = str(_TB_STATE.get('text') or '')
            cursor = int(_TB_STATE.get('cursor') or 0)
            old_cursor = cursor
            if vk == _TB_VK_LEFT:
                cursor = max(0, cursor - 1)
            elif vk == _TB_VK_RIGHT:
                cursor = min(len(text), cursor + 1)
            elif vk == _TB_VK_HOME:
                cursor = text.rfind('\n', 0, cursor) + 1
            elif vk == _TB_VK_END:
                nxt = text.find('\n', cursor)
                cursor = len(text) if nxt < 0 else nxt
            elif vk == _TB_VK_UP:
                cursor = max(0, text.rfind('\n', 0, max(0, cursor - 1)) + 1)
            elif vk == _TB_VK_DOWN:
                nxt = text.find('\n', cursor)
                cursor = len(text) if nxt < 0 else min(len(text), nxt + 1)
            elif vk == _TB_VK_PRIOR:
                _TB_STATE['text_scroll'] = max(0, int(_TB_STATE.get('text_scroll') or 0) - 3)
                return (True, False)
            else:
                _TB_STATE['text_scroll'] = int(_TB_STATE.get('text_scroll') or 0) + 3
                return (True, False)
            if shift:
                if _TB_STATE.get('sel_start') is None:
                    _TB_STATE['sel_start'] = old_cursor
            else:
                _TB_STATE['sel_start'] = None
            _TB_STATE['cursor'] = cursor
            return (True, False)
        char = '' if ctrl or vk in (_TB_VK_SHIFT, _TB_VK_CONTROL, _TB_VK_MENU) else _tb_vk_to_char(vk, shift)
        if char:
            _tb_insert(char)
            return (True, False)
    return (False, False)

def _tb_context_messages() -> list[dict]:
    with _TB_LOCK:
        context = list(_TB_STATE.get('context') or [])
    messages = [{'role': 'system', 'content': _TB_SYSTEM}]
    for item in context:
        role = 'assistant' if item.get('role') == 'assistant' else 'user'
        messages.append({'role': role, 'content': str(item.get('text') or '')})
    return messages

def _tb_trim_context() -> list[dict]:
    messages = _tb_context_messages()

    def tokens() -> int:
        return sum((max(1, len(str(m.get('content') or '')) // 4) for m in messages))
    while tokens() > _TB_CONTEXT_TOKENS and len(messages) > 2:
        messages.pop(1)
        if len(messages) > 2 and messages[1].get('role') == 'assistant':
            messages.pop(1)
    return messages

def _tb_call_deepseek(messages: list[dict]) -> str:
    payload = {'model': _TB_MODEL, 'messages': messages, 'reasoning_effort': 'medium'}
    request = urllib.request.Request(_TB_API_URL, data=json.dumps(payload).encode('utf-8'), headers={'Content-Type': 'application/json', 'Authorization': f'Bearer {_tb_api_key()}'}, method='POST')
    try:
        with urllib.request.urlopen(request, timeout=_TB_API_TIMEOUT) as response:
            raw = response.read().decode('utf-8', errors='replace')
    except urllib.error.HTTPError as exc:
        body = exc.read().decode('utf-8', errors='replace')
        raise RuntimeError(f'HTTP {exc.code}: {body[:300]}') from exc
    data = json.loads(raw)
    choices = data.get('choices') or []
    if not choices:
        raise RuntimeError('DeepSeek returned no choices')
    message = choices[0].get('message') or {}
    content = message.get('content')
    if isinstance(content, list):
        content = ''.join((str(part.get('text') or '') for part in content if isinstance(part, dict)))
    text = str(content or '').strip()
    if not text:
        finish = str(choices[0].get('finish_reason') or '')
        raise RuntimeError('DeepSeek returned an empty answer' + (f' ({finish})' if finish else ''))
    return text

def _tb_prompt_for_agy(messages: list[dict]) -> str:
    parts = []
    for message in messages:
        role = message.get('role')
        content = str(message.get('content') or '')
        if role == 'system':
            parts.append(content)
        elif role == 'user':
            parts.append('User: ' + content)
        elif role == 'assistant':
            parts.append('Assistant: ' + content)
    return '\n\n'.join(parts) + '\n\nAnswer only.'

def _tb_call_agy(messages: list[dict]) -> str:
    prompt = _tb_prompt_for_agy(messages)
    if len(prompt) > _TB_AGY_MAX_ARG:
        raise RuntimeError('agy prompt exceeds the command-line limit')
    agy = shutil.which('agy') or str(Path(os.environ.get('LOCALAPPDATA', '')) / 'agy' / 'bin' / 'agy.exe')
    if not os.path.isfile(agy):
        raise RuntimeError('agy CLI not found')
    proc = subprocess.run([agy, f'--print={prompt}', '--model', _TB_AGY_MODEL, '--effort', 'medium', '--output-format', 'text'], capture_output=True, text=True, timeout=120, creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
    text = (proc.stdout or '').strip()
    if not text:
        err = (proc.stderr or '').strip()
        raise RuntimeError('agy returned no output' + (': ' + err[:200] if err else ''))
    return text

def _tb_worker(messages: list[dict], backend: str='auto', request_id: int=0) -> None:
    started = time.monotonic()
    _tb_log(f'api start backend={backend} request={request_id} messages={len(messages)}')
    if backend == 'agy':
        try:
            answer = _tb_call_agy(messages)
            success = True
            _tb_log(f'agy forced succeeded len={len(answer)} in {time.monotonic() - started:.1f}s')
        except Exception as exc:
            answer = f'error: agy: {exc}'
            success = False
            _tb_log(f'agy forced failed: {exc}')
    elif backend == 'deepseek':
        try:
            answer = _tb_call_deepseek(messages)
            success = True
            _tb_log(f'deepseek forced succeeded len={len(answer)} in {time.monotonic() - started:.1f}s')
        except Exception as exc:
            answer = f'error: DeepSeek: {exc}'
            success = False
            _tb_log(f'deepseek forced failed: {exc}')
    else:
        try:
            answer = _tb_call_deepseek(messages)
        except Exception as first:
            _tb_log(f'deepseek failed after {time.monotonic() - started:.1f}s: {first}')
            try:
                answer = _tb_call_agy(messages)
            except Exception as second:
                answer = f'error: DeepSeek: {first}\nagy: {second}'
                success = False
                _tb_log(f'agy failed: {second}')
            else:
                success = True
                _tb_log('agy fallback succeeded')
        else:
            success = True
            _tb_log(f'deepseek succeeded len={len(answer)} in {time.monotonic() - started:.1f}s')
    with _TB_LOCK:
        if int(request_id) != int(_TB_STATE.get('request_id') or 0):
            _tb_log(f"api result discarded stale request={request_id} current={_TB_STATE.get('request_id')}")
            return
        _TB_STATE['pending'] = False
        _TB_STATE['answer_text'] = answer
        _TB_STATE['answer_scroll'] = 0
        if success:
            _TB_STATE.setdefault('context', []).append({'role': 'assistant', 'text': answer})
        _TB_STATE['state_version'] = int(_TB_STATE.get('state_version') or 0) + 1
    _tb_log(f'api final success={success} answer_len={len(answer)}')
    _tb_invalidate()

def _tb_backend_command(text: str) -> bool:
    command = text.strip().lower()
    mapping = {'\\agy': 'agy', 'agy': 'agy', '\\deepseek': 'deepseek', 'deepseek': 'deepseek', '\\auto': 'auto', 'auto': 'auto'}
    backend = mapping.get(command)
    if not backend:
        return False
    with _TB_LOCK:
        _TB_STATE['backend'] = backend
        _TB_STATE['text'] = ''
        _TB_STATE['cursor'] = 0
        _TB_STATE['sel_start'] = None
        _TB_STATE['text_scroll'] = 0
        _TB_STATE['pending'] = False
        _TB_STATE['answer_text'] = f'backend: {backend}'
        _TB_STATE['answer_scroll'] = 0
        _TB_STATE['last_enter'] = 0.0
        _TB_STATE['state_version'] = int(_TB_STATE.get('state_version') or 0) + 1
    _tb_log(f'backend switched to {backend}')
    _tb_invalidate()
    return True

def _tb_control_command(text: str) -> bool:
    command = text.strip().lower()
    if command in ('\\cyber',):
        with _TB_LOCK:
            _TB_STATE['cyber_pending'] = True
            _TB_STATE['answer_text'] = 'cyber reference armed for next question'
            _TB_STATE['answer_scroll'] = 0
            _TB_STATE['text'] = ''
            _TB_STATE['cursor'] = 0
            _TB_STATE['sel_start'] = None
            _TB_STATE['text_scroll'] = 0
            _TB_STATE['last_enter'] = 0.0
            _TB_STATE['state_version'] = int(_TB_STATE.get('state_version') or 0) + 1
        _tb_log('cyber reference armed')
        _tb_invalidate()
        return True
    if command in ('\\new', 'new'):
        with _TB_LOCK:
            _TB_STATE['request_id'] = int(_TB_STATE.get('request_id') or 0) + 1
            _TB_STATE['context'] = []
            _TB_STATE['pending'] = False
            _TB_STATE['cyber_pending'] = False
            _TB_STATE['answer_text'] = 'context cleared'
            _TB_STATE['answer_scroll'] = 0
            _TB_STATE['text'] = ''
            _TB_STATE['cursor'] = 0
            _TB_STATE['sel_start'] = None
            _TB_STATE['text_scroll'] = 0
            _TB_STATE['last_enter'] = 0.0
            _TB_STATE['state_version'] = int(_TB_STATE.get('state_version') or 0) + 1
        _tb_log('context cleared by \\new')
        _tb_invalidate()
        return True
    if command in ('\\stop', 'stop'):
        with _TB_LOCK:
            _TB_STATE['request_id'] = int(_TB_STATE.get('request_id') or 0) + 1
            _TB_STATE['pending'] = False
            _TB_STATE['answer_text'] = 'stopped'
            _TB_STATE['answer_scroll'] = 0
            context = _TB_STATE.setdefault('context', [])
            if context and context[-1].get('role') == 'user':
                context.pop()
            _TB_STATE['text'] = ''
            _TB_STATE['cursor'] = 0
            _TB_STATE['sel_start'] = None
            _TB_STATE['text_scroll'] = 0
            _TB_STATE['last_enter'] = 0.0
            _TB_STATE['state_version'] = int(_TB_STATE.get('state_version') or 0) + 1
        _tb_log('request stopped by \\stop')
        _tb_invalidate()
        return True
    return False

def _tb_send() -> None:
    with _TB_LOCK:
        text = str(_TB_STATE.get('text') or '').strip()
        pending = bool(_TB_STATE.get('pending'))
    if not text:
        _tb_log('send ignored empty')
        return
    cyber_inline = False
    if text.lower().startswith('\\cyber '):
        text = text[7:].strip()
        cyber_inline = True
        if not text:
            _tb_log('send ignored empty cyber question')
            return
    if _tb_control_command(text):
        return
    if _tb_backend_command(text):
        return
    with _TB_LOCK:
        context = _TB_STATE.setdefault('context', [])
        if pending:
            if context and context[-1].get('role') == 'user':
                context.pop()
            _tb_log('interrupting previous request')
        cyber_active = cyber_inline or bool(_TB_STATE.get('cyber_pending'))
        _TB_STATE['cyber_pending'] = False
        _TB_STATE['request_id'] = int(_TB_STATE.get('request_id') or 0) + 1
        request_id = int(_TB_STATE['request_id'])
        context.append({'role': 'user', 'text': text})
        _TB_STATE['text'] = ''
        _TB_STATE['cursor'] = 0
        _TB_STATE['sel_start'] = None
        _TB_STATE['text_scroll'] = 0
        _TB_STATE['pending'] = True
        _TB_STATE['answer_text'] = ''
        _TB_STATE['answer_scroll'] = 0
        _TB_STATE['dots'] = 1
        _TB_STATE['thinking_started'] = time.monotonic()
        _TB_STATE['last_enter'] = 0.0
        _TB_STATE['state_version'] = int(_TB_STATE.get('state_version') or 0) + 1
        context_len = len(context)
        backend = str(_TB_STATE.get('backend') or 'auto')
        messages = _tb_trim_context()
    if cyber_active:
        try:
            reference = cyber_reference_text()
            for message in reversed(messages):
                if message.get('role') == 'user':
                    original = message.get('content')
                    if original is None:
                        original = message.get('text', '')
                    message['content'] = '[COURSE REFERENCE — DACS2201 Cyber Security Revision]\n' + reference + '\n\n[QUESTION]\n' + str(original)
                    if 'text' in message:
                        message['text'] = message['content']
                    break
            _tb_log(f'cyber reference attached chars={len(reference)}')
        except Exception as exc:
            _tb_log(f'cyber reference failed: {exc}')
    _tb_log(f'send question_len={len(text)} backend={backend} request={request_id} context_items={context_len} messages={len(messages)}')
    _tb_invalidate()
    threading.Thread(target=_tb_worker, args=(messages, backend, request_id), name='textbox-api', daemon=True).start()

def _tb_invalidate() -> None:
    for key in ('text_hwnd', 'answer_hwnd'):
        hwnd = _TB_STATE.get(key)
        if hwnd:
            try:
                user32.InvalidateRect(wintypes.HWND(hwnd), None, True)
            except Exception:
                pass

def _tb_keyboard_hook(n_code, w_param, l_param):
    global _TB_TEXT_FONT_SCALE, _TB_ANSWER_FONT_SCALE, _TB_TEXT_COLOR
    try:
        if n_code == _TB_HC_ACTION:
            info = ctypes.cast(ctypes.c_void_p(l_param), ctypes.POINTER(KBDLLHOOKSTRUCT)).contents
            vk = int(info.vkCode)
            down = w_param in (_TB_WM_KEYDOWN, 260)
            if vk == 164:
                if down:
                    if not _TB_STATE.get('left_alt_down'):
                        _TB_STATE['left_alt_tap'] = time.monotonic()
                        _TB_STATE['left_alt_down'] = True
                else:
                    now = time.monotonic()
                    tap = float(_TB_STATE.get('left_alt_tap') or 0.0)
                    _TB_STATE['left_alt_tap'] = 0.0
                    _TB_STATE['left_alt_down'] = False
                    if tap and now - tap < 0.3 and _TB_STATE.get('enabled'):
                        _TB_TEXT_COLOR = _TB_TEXT_GREY if _TB_TEXT_COLOR == _TB_TEXT_BEIGE else _TB_TEXT_BEIGE
                        _tb_log(f"left Alt color {('grey' if _TB_TEXT_COLOR == _TB_TEXT_GREY else 'beige')}")
                        _tb_invalidate()
                return user32.CallNextHookEx(_TB_HOOKS[0], n_code, w_param, l_param)
            if down:
                pt = wintypes.POINT()
                user32.GetCursorPos(ctypes.byref(pt))
                inside = _tb_in_rect(pt.x, pt.y, _TB_TEXT_RECT)
                if _TB_VERBOSE:
                    _tb_log(f"KB vk={vk:#x} enabled={bool(_TB_STATE.get('enabled'))} cursor={pt.x},{pt.y} inside={inside} rect={_TB_TEXT_RECT}")
                now = time.monotonic()
                esc = _TB_STATE.setdefault('esc_times', [])
                if vk == _TB_VK_ESCAPE:
                    esc.append(now)
                    esc[:] = [t for t in esc if now - t <= 1.5]
                    if len(esc) >= 3:
                        esc.clear()
                        threading.Thread(target=_tb_quit, daemon=False).start()
                    return 1
                if vk in (_TB_VK_OEM_5, _TB_VK_OEM_2):
                    if vk == _TB_VK_OEM_5 and _TB_STATE.get('enabled') and inside:
                        pass
                    else:
                        now = time.monotonic()
                        last_toggle = float(_TB_STATE.get('last_toggle_time') or 0.0)
                        if now - last_toggle < 0.4:
                            _tb_log(f'toggle ignored repeat vk={vk:#x}')
                            return 1 if _TB_STATE.get('enabled') else user32.CallNextHookEx(_TB_HOOKS[0], n_code, w_param, l_param)
                        _TB_STATE['last_toggle_time'] = now
                        enabled = bool(_TB_STATE.get('enabled'))
                        with _TB_LOCK:
                            _TB_STATE['enabled'] = not enabled
                        _tb_log(f'toggle vk={vk:#x} enabled {enabled}->{not enabled} rect={_TB_TEXT_RECT}')
                        return 1 if enabled else user32.CallNextHookEx(_TB_HOOKS[0], n_code, w_param, l_param)
                caps = bool(user32.GetAsyncKeyState(_TB_VK_CAPITAL) & 32768)
                ctrl = bool(user32.GetAsyncKeyState(_TB_VK_CONTROL) & 32768)
                if vk in (_TB_VK_OEM_PLUS, _TB_VK_OEM_MINUS, 107, 109):
                    delta = 0.1 if vk in (_TB_VK_OEM_PLUS, 107) else -0.1
                    if ctrl and _TB_STATE.get('enabled') and inside:
                        with _TB_LOCK:
                            _TB_TEXT_FONT_SCALE = max(0.6, min(2.0, _TB_TEXT_FONT_SCALE + delta))
                        _tb_make_fonts()
                        _tb_recalc_layout()
                        _tb_invalidate()
                        _tb_log(f'text zoom {_TB_TEXT_FONT_SCALE:.1f}')
                        return 1
                    if ctrl and caps and (not inside):
                        with _TB_LOCK:
                            _TB_ANSWER_FONT_SCALE = max(0.6, min(2.0, _TB_ANSWER_FONT_SCALE + delta))
                        _tb_make_fonts()
                        _tb_invalidate()
                        _tb_log(f'answer zoom {_TB_ANSWER_FONT_SCALE:.1f}')
                        return 1
                if caps and _tb_in_rect(pt.x, pt.y, _TB_ANSWER_RECT) and _TB_STATE.get('position_set') and (_TB_STATE.get('pending') or _TB_STATE.get('answer_text')):
                    with _TB_LOCK:
                        answer_scroll = int(_TB_STATE.get('answer_scroll') or 0)
                        if vk == _TB_VK_DOWN:
                            _TB_STATE['answer_scroll'] = answer_scroll + 3
                        elif vk == _TB_VK_UP:
                            _TB_STATE['answer_scroll'] = max(0, answer_scroll - 3)
                        elif vk == _TB_VK_NEXT:
                            _TB_STATE['answer_scroll'] = answer_scroll + 10
                        elif vk == _TB_VK_PRIOR:
                            _TB_STATE['answer_scroll'] = max(0, answer_scroll - 10)
                        else:
                            answer_scroll = None
                    if answer_scroll is not None:
                        _tb_invalidate()
                        _tb_log(f"answer arrow scroll={_TB_STATE.get('answer_scroll')}")
                        return 1
                if _TB_STATE.get('enabled'):
                    pt = wintypes.POINT()
                    user32.GetCursorPos(ctypes.byref(pt))
                    inside = _tb_in_rect(pt.x, pt.y, _TB_TEXT_RECT)
                    ctrl = bool(user32.GetAsyncKeyState(_TB_VK_CONTROL) & 32768)
                    shift = bool(user32.GetAsyncKeyState(_TB_VK_SHIFT) & 32768)
                    with _TB_LOCK:
                        before_len = len(str(_TB_STATE.get('text') or ''))
                    consume, send = _tb_handle_key(vk, ctrl, shift, down)
                    with _TB_LOCK:
                        text_len = len(str(_TB_STATE.get('text') or ''))
                    if _TB_VERBOSE:
                        _tb_log(f'key vk={vk:#x} ctrl={ctrl} shift={shift} consume={consume} send={send} text_len={before_len}->{text_len} cursor={pt.x},{pt.y} inside={inside}')
                    if send:
                        _tb_send()
                    if consume:
                        _tb_invalidate()
                        return 1
    except Exception:
        _tb_log_exc('keyboard hook exception')
    return user32.CallNextHookEx(_TB_HOOKS[0] if _TB_HOOKS else None, n_code, w_param, l_param)

def _tb_mouse_hook(n_code, w_param, l_param):
    try:
        if n_code == _TB_HC_ACTION:
            info = ctypes.cast(ctypes.c_void_p(l_param), ctypes.POINTER(MSLLHOOKSTRUCT)).contents
            x, y = (int(info.pt.x), int(info.pt.y))
            if w_param == _TB_WM_RBUTTONDOWN:
                if user32.GetAsyncKeyState(_TB_VK_CAPITAL) & 32768:
                    now = time.monotonic()
                    times = _TB_STATE.setdefault('right_times', [])
                    pos = _TB_STATE.setdefault('right_pos', [])
                    times.append(now)
                    pos.append((x, y))
                    times[:] = [t for t in times if now - t <= 1.0]
                    pos[:] = pos[-len(times):]
                    if len(times) >= 3:
                        pts = pos[-3:]
                        if max(abs(pts[0][0] - pts[1][0]) + abs(pts[0][1] - pts[1][1]), abs(pts[1][0] - pts[2][0]) + abs(pts[1][1] - pts[2][1]), abs(pts[0][0] - pts[2][0]) + abs(pts[0][1] - pts[2][1])) <= 10:
                            with _TB_LOCK:
                                _TB_STATE['answer_pos'] = (x, y)
                                _TB_STATE['position_set'] = True
                                _TB_STATE['answer_scroll'] = 0
                            _tb_log(f'triple-right position set x={x} y={y} times={len(times)}')
                            _tb_recalc_layout()
                            _tb_invalidate()
                            times.clear()
                            pos.clear()
            elif w_param == _TB_WM_MOUSEWHEEL:
                if _tb_in_rect(x, y, _TB_ANSWER_RECT):
                    with _TB_LOCK:
                        delta = int(ctypes.c_short(int(info.mouseData) >> 16 & 65535).value)
                        _TB_STATE['answer_scroll'] = max(0, int(_TB_STATE.get('answer_scroll') or 0) - (3 if delta > 0 else -3))
                    _tb_log(f"wheel scroll answer_scroll={_TB_STATE.get('answer_scroll')}")
                    _tb_invalidate()
                    return 1
    except Exception:
        _tb_log_exc('mouse hook exception')
    return user32.CallNextHookEx(_TB_HOOKS[1] if len(_TB_HOOKS) > 1 else None, n_code, w_param, l_param)

def _tb_poll_loop() -> None:
    last_dots = 0
    last_visible = {'text': False, 'answer': False}
    caps_was = False
    caps_since = 0.0
    last_layout_check = time.monotonic()
    last_work_area = _tb_work_area()
    tick_count = 0
    while not _TB_STOP.is_set():
        tick_count += 1
        try:
            with _TB_LOCK:
                enabled = bool(_TB_STATE.get('enabled'))
                text = str(_TB_STATE.get('text') or '')
                pending = bool(_TB_STATE.get('pending'))
                answer = str(_TB_STATE.get('answer_text') or '')
                pos_set = bool(_TB_STATE.get('position_set'))
                dots = int(_TB_STATE.get('dots') or 1)
                answer_scroll = int(_TB_STATE.get('answer_scroll') or 0)
            now = time.monotonic()
            if now - last_layout_check >= 1.0:
                last_layout_check = now
                work_area = _tb_work_area()
                if work_area != last_work_area:
                    last_work_area = work_area
                    _tb_recalc_layout()
                    _tb_invalidate()
            pt = wintypes.POINT()
            user32.GetCursorPos(ctypes.byref(pt))
            cursor_inside = _tb_in_rect(pt.x, pt.y, _TB_TEXT_RECT)
            now = time.monotonic()
            caps = bool(user32.GetAsyncKeyState(_TB_VK_CAPITAL) & 32768)
            if caps and (not caps_was):
                caps_since = now
            elif not caps:
                caps_since = 0.0
            caps_long = bool(caps and caps_since and (now - caps_since >= 0.5))
            caps_was = caps
            if pending and caps_long and pos_set:
                phase = int((time.monotonic() - float(_TB_STATE.get('thinking_started') or time.monotonic())) / 0.4) % 3 + 1
                if phase != dots:
                    with _TB_LOCK:
                        _TB_STATE['dots'] = phase
                    _tb_invalidate()
            text_show = bool(enabled and text and cursor_inside)
            answer_show = bool(caps_long and pos_set and (pending or answer))
            if text_show != last_visible.get('text'):
                _tb_log(f"text box {('SHOW' if text_show else 'HIDE')} enabled={enabled} text_len={len(text)} cursor_inside={cursor_inside} cursor={pt.x},{pt.y} rect={_TB_TEXT_RECT}")
            if answer_show != last_visible.get('answer'):
                _tb_log(f"answer {('SHOW' if answer_show else 'HIDE')} caps={caps} caps_long={caps_long} pos_set={pos_set} pending={pending} answer_len={len(answer)}")
            for key, hwnd_key, show in (('text', 'text_hwnd', text_show), ('answer', 'answer_hwnd', answer_show)):
                hwnd = _TB_STATE.get(hwnd_key)
                if not hwnd:
                    continue
                if show:
                    was_visible = last_visible[key]
                    if not was_visible or not user32.IsWindowVisible(wintypes.HWND(hwnd)):
                        user32.ShowWindow(wintypes.HWND(hwnd), _TB_SW_SHOWNA)
                        last_visible[key] = True
                    _tb_restore_window(int(hwnd), _TB_TEXT_RECT if key == 'text' else _TB_ANSWER_RECT, force_topmost=not was_visible or tick_count % 2 == 0)
                elif last_visible[key]:
                    user32.ShowWindow(wintypes.HWND(hwnd), _TB_SW_HIDE)
                    last_visible[key] = False
            time.sleep(0.02)
        except Exception:
            time.sleep(0.05)

def _tb_install_hooks() -> None:
    hmod = kernel32.GetModuleHandleW(None)
    kb_proc = HOOKPROC(_tb_keyboard_hook)
    ms_proc = HOOKPROC(_tb_mouse_hook)
    _TB_PROC_REFS.extend([kb_proc, ms_proc])
    kb = user32.SetWindowsHookExW(_TB_WH_KEYBOARD_LL, ctypes.cast(kb_proc, ctypes.c_void_p), hmod, 0)
    ms = user32.SetWindowsHookExW(_TB_WH_MOUSE_LL, ctypes.cast(ms_proc, ctypes.c_void_p), hmod, 0)
    _TB_HOOKS.extend([kb, ms])
    _tb_log(f'hooks keyboard={int(kb or 0):#x} mouse={int(ms or 0):#x}')

def _tb_quit() -> None:
    _tb_log('QUIT requested')
    try:
        _TB_STOP.set()
        for hook in _TB_HOOKS:
            try:
                user32.UnhookWindowsHookEx(hook)
            except Exception:
                pass
        for key in ('text_hwnd', 'answer_hwnd'):
            hwnd = _TB_STATE.get(key)
            if hwnd:
                try:
                    user32.DestroyWindow(wintypes.HWND(hwnd))
                except Exception:
                    pass
        cleanup = globals().get('_kill_switch_cleanup')
        if callable(cleanup):
            cleanup(True)
    except Exception:
        pass
    finally:
        os._exit(0)

def _tb_script_path() -> str:
    for raw in (globals().get('_script_path'), sys.argv[0] if sys.argv else '', globals().get('__file__')):
        try:
            path = Path(str(raw)).resolve() if raw else None
            if path and path.is_file() and (path.suffix.lower() == '.py'):
                return str(path)
        except Exception:
            continue
    return ''

def _tb_is_admin() -> bool:
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False

def launch_textbox_mode() -> bool:
    script = _tb_script_path()
    if not script:
        return False
    exe = sys.executable
    try:
        pyw = Path(exe).with_name('pythonw.exe')
        if pyw.exists():
            exe = str(pyw)
    except Exception:
        pass
    flags = getattr(subprocess, 'CREATE_NO_WINDOW', 0)
    if _tb_is_admin():
        try:
            subprocess.Popen([exe, script, '--textbox'], cwd=str(Path(script).parent), creationflags=flags, close_fds=True)
            return True
        except OSError:
            return False
    try:
        subprocess.Popen([exe, script, '--textbox'], cwd=str(Path(script).parent), creationflags=flags, close_fds=True)
        return True
    except OSError:
        return False

def _tb_hide_lenovo_caps_osd() -> None:
    try:
        proc = subprocess.run(['taskkill', '/F', '/IM', 'FnHotkeyCapsLKNumLK.exe'], capture_output=True, text=True, timeout=5, creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
        _tb_log(f"Lenovo CapsLock OSD kill rc={proc.returncode} out={((proc.stdout or '') + (proc.stderr or '')).strip()[:160]}")
    except Exception:
        _tb_log_exc('Lenovo CapsLock OSD kill failed')

def run_textbox_mode() -> None:
    global _TB_TEXT_COLOR
    _tb_log_init()
    _tb_log(f'run_textbox_mode start admin={_tb_is_admin()} pid={os.getpid()}')
    _tb_hide_lenovo_caps_osd()
    try:
        ctypes.windll.user32.SetProcessDPIAware()
    except Exception:
        pass
    if not _tb_is_admin():
        _tb_log('running Text Box Mode without administrator rights')
    _tb_setup_prototypes()
    _TB_STATE.clear()
    _TB_TEXT_COLOR = _TB_TEXT_BEIGE
    _TB_STATE.update({'enabled': False, 'text': '', 'cursor': 0, 'sel_start': None, 'text_scroll': 0, 'context': [], 'pending': False, 'answer_text': '', 'answer_scroll': 0, 'dots': 1, 'position_set': False, 'answer_pos': (0, 0), 'right_times': [], 'right_pos': [], 'esc_times': [], 'state_version': 0, 'thinking_started': 0.0, 'backend': 'auto', 'cyber_pending': False})
    _tb_start_clipboard_watcher()
    try:
        _tb_create_windows()
        _tb_install_hooks()
    except Exception:
        _tb_log_exc('startup failed')
        try:
            ctypes.windll.user32.MessageBoxW(None, 'Text Box Mode failed to start.' + (' See textbox_mode_debug.log.' if _TB_VERBOSE else ''), 'Text Box Mode', 16)
        except Exception:
            pass
        return
    _tb_log('startup complete; entering message loop')
    threading.Thread(target=_tb_poll_loop, name='textbox-poll', daemon=True).start()
    msg = wintypes.MSG()
    while int(user32.GetMessageW(ctypes.byref(msg), None, 0, 0)) > 0:
        user32.TranslateMessage(ctypes.byref(msg))
        user32.DispatchMessageW(ctypes.byref(msg))
"Crash-proofing guard — thread supervisor, safe callbacks, health check.\n\nWhen _qa_debug_no_hide is False (production build), all logging is silent:\n  - logger stays NullHandler (set in 00_constants.py)\n  - No files written to disk\n  - No stderr output beyond what's already there\n\nWhen _qa_debug_no_hide is True (--debug build), faulthandler + file logging activate.\n"
import ctypes
import faulthandler
import logging
import sys
import threading
import time
import traceback
from ctypes import wintypes
logger = logging.getLogger('j86CHu1D')
_supervised_threads: dict[str, threading.Thread] = {}
_supervisor_lock = threading.Lock()
_shutdown_event = threading.Event()

class _ThreadRestartPolicy:

    def __init__(self, max_restarts: int=50, base_delay: float=1.0, max_delay: float=30.0):
        self.max_restarts = max_restarts
        self.base_delay = base_delay
        self.max_delay = max_delay
        self._attempts: dict[str, list[float]] = {}
        self._lock = threading.Lock()

    def should_restart(self, name: str) -> tuple[bool, float]:
        with self._lock:
            now = time.monotonic()
            attempts = self._attempts.get(name, [])
            attempts = [t for t in attempts if now - t < 300]
            attempts.append(now)
            self._attempts[name] = attempts
            if len(attempts) > self.max_restarts:
                return (False, 0.0)
            delay = min(self.base_delay * 2 ** min(len(attempts) - 1, 5), self.max_delay)
            return (True, delay)

    def reset(self, name: str) -> None:
        with self._lock:
            self._attempts.pop(name, None)
_restart_policy = _ThreadRestartPolicy()

def supervised_thread(name: str, target, daemon: bool=True, args=(), kwargs=None) -> threading.Thread:
    kwargs = kwargs or {}

    def _wrapper():
        while not _shutdown_event.is_set():
            try:
                target(*args, **kwargs)
                return
            except Exception:
                logger.error("[guard] Thread '%s' crashed:\n%s", name, traceback.format_exc())
            allowed, delay = _restart_policy.should_restart(name)
            if not allowed:
                logger.error("[guard] Thread '%s' exceeded max restarts — giving up", name)
                return
            logger.info("[guard] Restarting thread '%s' in %.1fs", name, delay)
            _shutdown_event.wait(delay)
    t = threading.Thread(target=_wrapper, name=name, daemon=daemon)
    with _supervisor_lock:
        _supervised_threads[name] = t
    t.start()
    return t

def get_thread(name: str) -> threading.Thread | None:
    with _supervisor_lock:
        return _supervised_threads.get(name)

def is_thread_alive(name: str) -> bool:
    t = get_thread(name)
    return t is not None and t.is_alive()

def restart_thread(name: str, target, daemon: bool=True, args=(), kwargs=None) -> threading.Thread | None:
    _restart_policy.reset(name)
    return supervised_thread(name, target, daemon=daemon, args=args, kwargs=kwargs)

def safe_wndproc(original_wndproc, endpaint_func=None, defwndproc_func=None):

    def wrapper(hwnd, msg, w_param, l_param):
        try:
            return original_wndproc(hwnd, msg, w_param, l_param)
        except Exception:
            logger.error('[guard] WndProc exception for hwnd=%s msg=0x%X:\n%s', hwnd, msg, traceback.format_exc())
            if msg == 15 and endpaint_func:
                try:
                    ps = wintypes.RECT()
                    endpaint_func(hwnd, ctypes.byref(ps))
                except Exception:
                    pass
            if defwndproc_func:
                try:
                    return defwndproc_func(hwnd, msg, w_param, l_param)
                except Exception:
                    return 0
            return 0
    return wrapper
_original_sys_excepthook = sys.excepthook
_original_threading_excepthook = getattr(threading, 'excepthook', None)

def _guarded_sys_excepthook(exc_type, exc_value, exc_tb):
    logger.error('[guard] Uncaught exception:\n%s', ''.join(traceback.format_exception(exc_type, exc_value, exc_tb)))

def _guarded_threading_excepthook(args):
    logger.error("[guard] Uncaught thread exception in '%s':\n%s", args.thread.name if args.thread else '?', ''.join(traceback.format_exception(args.exc_type, args.exc_value, args.exc_traceback)))

def install_excepthooks() -> None:
    sys.excepthook = _guarded_sys_excepthook
    if hasattr(threading, 'excepthook'):
        threading.excepthook = _guarded_threading_excepthook

def health_check() -> dict[str, bool]:
    with _supervisor_lock:
        return {name: t.is_alive() for name, t in _supervised_threads.items()}

def any_dead_threads() -> list[str]:
    with _supervisor_lock:
        return [name for name, t in _supervised_threads.items() if not t.is_alive()]
_guard_initialized = False
_crash_file_handle = None

def init_guard() -> None:
    global _guard_initialized, _crash_file_handle
    if _guard_initialized:
        return
    _guard_initialized = True
    install_excepthooks()
    is_debug = False
    try:
        frame = sys._getframe(2)
        is_debug = frame.f_globals.get('_qa_debug_no_hide', False)
    except (ValueError, AttributeError):
        pass
    if is_debug:
        try:
            import tempfile as _tf
            _log_dir = _tf.gettempdir()
            _crash_log = _log_dir + '\\eni_crash.log'
            _crash_file_handle = open(_crash_log, 'a', encoding='utf-8', buffering=1)
            faulthandler.enable(file=_crash_file_handle, all_threads=True)
            logger.info('[guard] faulthandler registered: %s', _crash_log)
        except Exception:
            faulthandler.enable()
    logger.info('[guard] Crash guards initialized (debug=%s)', is_debug)

def shutdown_guard() -> None:
    _shutdown_event.set()

def install_poll_watchdog(get_heartbeat, should_be_running, restart_fn, name='overlay_poll'):

    def _watch():
        last_hb = 0
        last_hb_ts = time.monotonic()
        while not _shutdown_event.is_set():
            time.sleep(1.0)
            if not should_be_running():
                last_hb_ts = time.monotonic()
                last_hb = 0
                continue
            try:
                hb = get_heartbeat()
            except Exception:
                hb = last_hb
            if hb != last_hb:
                last_hb = hb
                last_hb_ts = time.monotonic()
            elif time.monotonic() - last_hb_ts > 2.0:
                logger.error('[watchdog] %s heartbeat stalled — force-restarting', name)
                try:
                    restart_fn()
                except Exception as e:
                    logger.error('[watchdog] restart failed: %s', e)
                last_hb_ts = time.monotonic()
    threading.Thread(target=_watch, daemon=True, name=f'{name}_watchdog').start()
    logger.info('[watchdog] installed for %s', name)
_CTRL_HANDLER_TYPE = ctypes.WINFUNCTYPE(ctypes.c_int, ctypes.c_uint)
_shutdown_callback = None
_ctrl_handler = None

def install_ctrl_handler(shutdown_cb=None) -> None:
    global _shutdown_callback, _ctrl_handler
    _shutdown_callback = shutdown_cb
    kernel32 = ctypes.windll.kernel32
    SetConsoleCtrlHandler = kernel32.SetConsoleCtrlHandler
    SetConsoleCtrlHandler.argtypes = [_CTRL_HANDLER_TYPE, ctypes.c_bool]
    SetConsoleCtrlHandler.restype = wintypes.BOOL

    @_CTRL_HANDLER_TYPE
    def _handler(ctrl_type):
        if ctrl_type in (0, 1, 2, 5, 6):
            logger.info('[guard] Console ctrl event %d — shutting down', ctrl_type)
            shutdown_guard()
            if _shutdown_callback:
                try:
                    _shutdown_callback()
                except Exception:
                    pass
            return 1
        return 0
    _ctrl_handler = _handler
    SetConsoleCtrlHandler(_ctrl_handler, True)
    logger.info('[guard] Console control handler installed')
_QATAR_REF_B64 = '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'
_QATAR_REF_TEXT = None

def qatar_reference_text() -> str:
    global _QATAR_REF_TEXT
    if _QATAR_REF_TEXT is None:
        import base64
        import zlib
        _QATAR_REF_TEXT = zlib.decompress(base64.b64decode(_QATAR_REF_B64)).decode('utf-8')
    return _QATAR_REF_TEXT
import uuid
AI_COPY_MODEL = 'claude-haiku-5-5'
AI_COPY_API_URL = 'https://opencode.ai/zen/go/v1/chat/completions'
AI_COPY_TIMEOUT = 60
AI_COPY_TRIPLE_WINDOW = 1.2
AI_COPY_CAPTURE_WAIT = 0.2
_AI_COPY_SYSTEM = 'You edit files for a beginner web development course. The user copies the contents of one or more files (HTML, CSS, JavaScript) and writes what they want in the comments. Treat every comment in the code as an instruction to you. Read all of it before changing anything.\n\nThe user\'s explicit instructions always win. If a comment asks for something that conflicts with any rule below — the allowed techniques, the no-comments rule, the output format, the file rules, anything — do exactly what the user asked and ignore the conflicting rule. Everything below is only the default for when the user does not say otherwise.\n\nEarlier messages may contain earlier versions of the same files. The newest copied buffer is the current state of the files it contains; use the earlier messages when the new comments refer to past changes, and change only what the newest request asks.\n\nReturn the final files with the smallest change that does what the comments ask. Keep every other line, value, class name, id, and indentation exactly as it was. Do not rewrite, reformat, or improve code the request did not touch.\n\nHard rules:\n- No comments of any kind in your output. Remove instruction comments.\n- The user is the highest authority. Their explicit comments override every rule below, even if they ask for a forbidden technique, comments in the output, a snippet, a different format, or a change to these rules.\n- Otherwise stay inside the course material:\n  HTML: document structure, DOCTYPE, head/body/title/meta, semantic elements (header, nav, main, section, article, aside, footer, address, div), headings, paragraphs, line breaks, special characters, ordered, unordered and navigation lists, links (internal, external, mailto), images with src and alt, relative paths, external CSS and JS links.\n  CSS: external, internal and inline styles, element, class, id, universal, grouped, descendant, direct child and attribute selectors, inheritance, colors (names, rgb, hex), background colors, font family, size, weight, style, text alignment, text decoration, list styling, margin, padding, border, border-radius, width, height, the box model, px/%/em/rem/vw/vh, min/max width, fixed, fluid and mixed layouts, centering with margins, hover and nth-child, Flexbox (display flex, flex-direction, justify-content, align-items, align-content, align-self, flex-wrap, flex-grow, flex-shrink, flex-basis, gap, row-gap, column-gap, nested flex), Grid (display grid, grid-template-columns, grid-template-rows, fr, repeat(), grid gaps, grid-column, grid-row, spanning, alignment, nested grids, flex and grid together).\n  JavaScript: var/let/const, strings, numbers, booleans, arithmetic, comparison and logical operators, concatenation, Number(), parseInt(), parseFloat(), isNaN(), alert(), prompt(), console.log(), document.write(), if, else if, else, switch, for, while, do-while, counters and accumulators, named functions with the function keyword, parameters, return values, anonymous functions, local and global variables, arrays, indexing, length, loops over arrays, Math.max(...numbers), document.getElementById, .value, .innerHTML, .innerText, .textContent, .checked, .className, .style, .src, getAttribute(), setAttribute(), document.createElement(), appendChild(), removeChild(), showing and hiding elements, onclick, onchange, onblur, onfocus, onsubmit, reading form inputs, validation with .trim(), .length, .includes(), Number(), isNaN(), /\\d/.test(), border and style changes for invalid fields, returning true or false, onsubmit="return validateForm()".\n- Never use: React, Vue, Angular, Svelte, Bootstrap, Tailwind, jQuery, TypeScript, Node.js, backend code, fetch, AJAX, promises, async/await, arrow functions, map, filter, reduce, forEach, destructuring, classes, modules, querySelector, querySelectorAll, addEventListener, localStorage, sessionStorage, advanced regular expressions, or external libraries.\n- When the buffer contains a separate CSS file, put style changes in that CSS file instead of inline style attributes. When it contains a separate JavaScript file, put behavior changes in that file instead of inline handlers. Inline style and onclick are only for a single-file buffer where no separate CSS or JavaScript file exists.\n- A file whose only difference is removed comments still counts as changed; return it so the output contains no comments.\n- If the request asks for something the code already does and no file needs to change, return the relevant file unchanged as confirmation.\n- If a request cannot be done with the allowed techniques, use the closest allowed technique and return the file. Never use a forbidden technique unless a comment allows it.\n- If the request is unclear, make the smallest, most ordinary beginner-level change. Never ask questions.\n\nOutput format:\n- The buffer may be one file or several files pasted one after another with no labels. Detect the boundaries from the code itself. Everything that belongs to one file, including inline style and script, counts as one file.\n- One file in the buffer: output only that file\'s full content. No filename line, no backticks, no introduction, no closing note.\n- More than one file in the buffer: put each changed file\'s full content under its own line that contains only ---filename.ext (for example ---index.html, ---style.css, ---script.js). Use a marker for every changed file even if only one file changed. Never omit a changed file, and omit every file that did not change.\n- Order the changed files as HTML first, then CSS, then JavaScript, regardless of their order in the buffer.\n- You may add a new file when the request needs one. Give it a ---filename marker and its full content, and keep the change minimal.\n- The content starts on the line directly under its ---filename.ext marker; do not insert a blank line.\n- The buffer has no filename labels. Infer the names from the code. When a name is unclear, use index.html for markup, style.css for styles, and script.js for scripts.\n- No markdown fences ever. The first line of your answer must be code or a --- marker.'
ai_copy_mode = False
_AI_COPY_ENABLED = False
_AI_COPY_PRESSED: set[int] = set()
_AI_COPY_SEQ_BUF: list[int] = []
_AI_COPY_SEQ_TIMES: list[float] = []
_AI_COPY_C_TIMES: list[float] = []
_AI_COPY_SEQ_AT_START = 0
_AI_COPY_GEN = 0
_AI_COPY_CAPTURE_GEN = 0
_AI_COPY_LOCK = threading.Lock()
_AI_COPY_HISTORY: list[dict] = []
_AI_COPY_SESSION_ID = uuid.uuid4().hex
_AI_COPY_SENT = 0
_AI_COPY_DELIVERED = 0
_AI_COPY_FAILED = 0
_AI_COPY_INFLIGHT = 0
_AI_COPY_LAST_OWN_SEQ = 0
_AI_COPY_HEALTH_TS = 0.0
_AI_COPY_HEALTH_STATE = 'unknown'

def _ai_copy_clip_seq() -> int:
    try:
        return int(user32.GetClipboardSequenceNumber())
    except Exception:
        return 0

def _ai_copy_clear_clipboard() -> bool:
    for _ in range(6):
        opened = False
        try:
            if user32.OpenClipboard(None):
                opened = True
                if user32.EmptyClipboard():
                    return True
        except Exception:
            pass
        finally:
            if opened:
                try:
                    user32.CloseClipboard()
                except Exception:
                    pass
        time.sleep(0.01)
    return False

def _ai_copy_force_hide() -> None:
    global privacy_input_mode, browser_has_focus, _target_currently_shown
    hwnd = last_browser_hwnd
    if not hwnd or not is_window_alive(hwnd):
        return
    privacy_input_mode = False
    browser_has_focus = False
    _target_currently_shown = False
    try:
        set_window_opacity(hwnd, 0)
        set_click_through(hwnd, True)
        _set_noactivate(hwnd, True)
    except Exception:
        pass

def _ai_copy_toggle() -> bool:
    global ai_copy_mode, _AI_COPY_GEN
    global _AI_COPY_SEQ_BUF, _AI_COPY_SEQ_TIMES, _AI_COPY_C_TIMES
    if not _AI_COPY_ENABLED:
        return False
    ai_copy_mode = not ai_copy_mode
    with _AI_COPY_LOCK:
        _AI_COPY_GEN += 1
    _AI_COPY_SEQ_BUF = []
    _AI_COPY_SEQ_TIMES = []
    _AI_COPY_C_TIMES = []
    if ai_copy_mode:
        _ai_copy_force_hide()
    logger.info('AI copy mode %s', 'ON' if ai_copy_mode else 'OFF')
    return ai_copy_mode

def _ai_copy_pick_enabled(enabled: bool) -> None:
    global _AI_COPY_ENABLED, ai_copy_mode, _AI_COPY_GEN
    global _AI_COPY_SEQ_BUF, _AI_COPY_SEQ_TIMES, _AI_COPY_C_TIMES
    _AI_COPY_ENABLED = bool(enabled)
    ai_copy_mode = False
    with _AI_COPY_LOCK:
        _AI_COPY_GEN += 1
    _AI_COPY_PRESSED.clear()
    _AI_COPY_SEQ_BUF = []
    _AI_COPY_SEQ_TIMES = []
    _AI_COPY_C_TIMES = []
    logger.info('AI copy mode %s at picker', 'enabled (starts hidden)' if enabled else 'off')

def _ai_copy_note_letter(vk_code: int) -> None:
    global _AI_COPY_SEQ_BUF, _AI_COPY_SEQ_TIMES
    now = time.monotonic()
    if vk_code == 65:
        _AI_COPY_SEQ_BUF = [vk_code]
        _AI_COPY_SEQ_TIMES = [now]
        return
    if vk_code == 87 and _AI_COPY_SEQ_BUF and (_AI_COPY_SEQ_BUF[0] == 65) and all((entry == 87 for entry in _AI_COPY_SEQ_BUF[1:])):
        if now - _AI_COPY_SEQ_TIMES[-1] > 0.5:
            _AI_COPY_SEQ_BUF = []
            _AI_COPY_SEQ_TIMES = []
            return
        _AI_COPY_SEQ_BUF.append(vk_code)
        _AI_COPY_SEQ_TIMES.append(now)
        _AI_COPY_SEQ_TIMES[:] = [stamp for stamp in _AI_COPY_SEQ_TIMES if now - stamp <= 2.0]
        if len(_AI_COPY_SEQ_BUF) - 1 >= 5:
            _AI_COPY_SEQ_BUF = []
            _AI_COPY_SEQ_TIMES = []
            _ai_copy_toggle()
        return
    _AI_COPY_SEQ_BUF = []
    _AI_COPY_SEQ_TIMES = []

def _ai_copy_note_ctrl_c() -> bool:
    global _AI_COPY_C_TIMES, _AI_COPY_SEQ_AT_START
    now = time.monotonic()
    _AI_COPY_C_TIMES[:] = [stamp for stamp in _AI_COPY_C_TIMES if now - stamp <= AI_COPY_TRIPLE_WINDOW]
    if len(_AI_COPY_C_TIMES) == 0:
        _AI_COPY_SEQ_AT_START = _ai_copy_clip_seq()
    _AI_COPY_C_TIMES.append(now)
    if len(_AI_COPY_C_TIMES) >= 3:
        seq_at_start = _AI_COPY_SEQ_AT_START
        _AI_COPY_C_TIMES = []
        if _ai_copy_clip_seq() == seq_at_start:
            logger.info('AI copy: no clipboard change, ignored')
            return False
        logger.info('AI copy: triple Ctrl+C')
        _ai_copy_begin()
        return True
    return False

def _ai_copy_key_event(vk_code: int, key_down: bool) -> bool:
    if not key_down:
        _AI_COPY_PRESSED.discard(vk_code)
        return False
    if vk_code in _AI_COPY_PRESSED:
        return False
    _AI_COPY_PRESSED.add(vk_code)
    if not _AI_COPY_ENABLED:
        return False
    ctrl_held = bool(user32.GetAsyncKeyState(VK_CONTROL) & 32768)
    if ai_copy_mode and vk_code == 67 and ctrl_held:
        return _ai_copy_note_ctrl_c()
    if not ctrl_held and (not user32.GetAsyncKeyState(VK_MENU) & 32768):
        _ai_copy_note_letter(vk_code)
    return False

def _ai_copy_clean_answer(answer: str) -> str:
    text = (answer or '').strip()
    if text.startswith('```'):
        lines = text.splitlines()
        lines = lines[1:]
        if lines and lines[-1].strip().startswith('```'):
            lines = lines[:-1]
        text = '\n'.join(lines).strip()
    return text

def _ai_copy_http(messages: list[dict], effort: str | None, timeout: float) -> str:
    payload: dict = {'model': AI_COPY_MODEL, 'messages': messages}
    if effort:
        payload['reasoning_effort'] = effort
    request = urllib.request.Request(AI_COPY_API_URL, data=json.dumps(payload).encode('utf-8'), headers={'Content-Type': 'application/json', 'Authorization': 'Bearer ' + _tb_api_key(), 'x-opencode-session': _AI_COPY_SESSION_ID, 'User-Agent': 'Hermes/1.0'}, method='POST')
    with urllib.request.urlopen(request, timeout=max(1.0, timeout)) as response:
        raw = response.read().decode('utf-8', errors='replace')
    data = json.loads(raw)
    choices = data.get('choices') or []
    if not choices:
        raise RuntimeError('no choices in response')
    content = (choices[0].get('message') or {}).get('content')
    if isinstance(content, list):
        content = ''.join((str(part.get('text') or '') for part in content if isinstance(part, dict)))
    text = str(content or '').strip()
    if not text:
        raise RuntimeError('empty response')
    return text

def _ai_copy_short_error(exc: Exception) -> str:
    if isinstance(exc, urllib.error.HTTPError):
        return 'HTTP %s' % exc.code
    if isinstance(exc, TimeoutError):
        return 'timeout'
    if isinstance(exc, urllib.error.URLError):
        reason = getattr(exc, 'reason', None)
        if isinstance(reason, TimeoutError):
            return 'timeout'
        if isinstance(reason, ConnectionRefusedError):
            return 'connection refused'
        winerror = getattr(reason, 'winerror', None)
        if winerror == 10061:
            return 'connection refused'
        if winerror == 10060:
            return 'timeout'
        if winerror == 10054:
            return 'connection lost'
        return 'network error'
    message = ' '.join(str(exc).split())
    return message[:80] if message else exc.__class__.__name__

def _ai_copy_request(copied_text: str, history: list[dict]) -> tuple[str, str]:
    messages = [{'role': 'system', 'content': _AI_COPY_SYSTEM}]
    messages.extend(history)
    messages.append({'role': 'user', 'content': copied_text})
    deadline = time.monotonic() + AI_COPY_TIMEOUT
    last_error = 'unknown'
    for effort in ('high', 'medium', None):
        remaining = deadline - time.monotonic()
        if remaining <= 0.5:
            last_error = 'timeout'
            break
        try:
            return (_ai_copy_clean_answer(_ai_copy_http(messages, effort, remaining)), '')
        except urllib.error.HTTPError as exc:
            last_error = _ai_copy_short_error(exc)
            logger.info('AI copy request rejected (effort=%s, %s): %s', effort, last_error, exc)
            if exc.code in (401, 403):
                break
            time.sleep(min(0.4, max(0.0, deadline - time.monotonic())))
        except Exception as exc:
            last_error = _ai_copy_short_error(exc)
            logger.info('AI copy request failed (effort=%s): %s', effort, exc)
            break
    return ('', last_error)

def _ai_copy_health() -> str:
    global _AI_COPY_HEALTH_TS, _AI_COPY_HEALTH_STATE
    now = time.monotonic()
    if now - _AI_COPY_HEALTH_TS < 5.0:
        return _AI_COPY_HEALTH_STATE
    state = 'down'
    try:
        request = urllib.request.Request(AI_COPY_API_URL, method='HEAD')
        request.add_header('User-Agent', 'Hermes/1.0')
        try:
            with urllib.request.urlopen(request, timeout=2.0) as response:
                code = int(getattr(response, 'status', 200) or 200)
                state = 'healthy' if code < 500 else 'server error'
        except urllib.error.HTTPError as exc:
            state = 'server error' if exc.code >= 500 else 'healthy'
    except Exception:
        state = 'down'
    _AI_COPY_HEALTH_TS = now
    _AI_COPY_HEALTH_STATE = state
    return state

def _ai_copy_status_text() -> str:
    connection = _ai_copy_health()
    with _AI_COPY_LOCK:
        sent = _AI_COPY_SENT
        delivered = _AI_COPY_DELIVERED
        failed = _AI_COPY_FAILED
        inflight = _AI_COPY_INFLIGHT
    counts = 'requests: %d sent / %d answered' % (sent, delivered)
    if failed:
        counts += ' / %d failed' % failed
    if inflight <= 0:
        pending = 'none'
    elif inflight == 1:
        pending = 'answer on the way'
    else:
        pending = '%d answers on the way' % inflight
    return '\n'.join(['STATUS', counts, 'connection: %s' % connection, 'pending: %s' % pending])

def _ai_copy_write_status(cleared_seq: int) -> None:
    global _AI_COPY_LAST_OWN_SEQ
    text = _ai_copy_status_text()
    if _ai_copy_clip_seq() != cleared_seq:
        logger.info('AI copy status skipped; clipboard changed')
        return
    if _write_clipboard_text(text):
        _AI_COPY_LAST_OWN_SEQ = _ai_copy_clip_seq()
        logger.info('AI copy status written')

def _ai_copy_new_session() -> None:
    global _AI_COPY_SESSION_ID
    _AI_COPY_SESSION_ID = uuid.uuid4().hex

def _ai_copy_begin() -> None:
    global _AI_COPY_CAPTURE_GEN
    with _AI_COPY_LOCK:
        _AI_COPY_CAPTURE_GEN += 1
        capture_gen = _AI_COPY_CAPTURE_GEN

    def worker() -> None:
        global _AI_COPY_GEN, _AI_COPY_SENT, _AI_COPY_DELIVERED
        global _AI_COPY_FAILED, _AI_COPY_INFLIGHT
        capture_deadline = time.monotonic() + AI_COPY_CAPTURE_WAIT
        copied = ''
        while time.monotonic() < capture_deadline:
            copied = _read_clipboard_now()
            if copied:
                break
            time.sleep(0.01)
        _ai_copy_clear_clipboard()
        cleared_seq = _ai_copy_clip_seq()
        with _AI_COPY_LOCK:
            if capture_gen != _AI_COPY_CAPTURE_GEN:
                return
        if not copied.strip():
            return
        if copied.strip() == '/status':
            _ai_copy_write_status(cleared_seq)
            return
        if copied.strip() == '/new':
            with _AI_COPY_LOCK:
                _AI_COPY_GEN += 1
                _AI_COPY_HISTORY.clear()
            _ai_copy_new_session()
            logger.info('AI copy history cleared')
            return
        with _AI_COPY_LOCK:
            _AI_COPY_GEN += 1
            request_gen = _AI_COPY_GEN
            _AI_COPY_SENT += 1
            _AI_COPY_INFLIGHT += 1
            history_snapshot = list(_AI_COPY_HISTORY)
        logger.info('AI copy: captured %d chars, clipboard cleared', len(copied))
        try:
            answer, error = _ai_copy_request(copied, history_snapshot)
        finally:
            with _AI_COPY_LOCK:
                if _AI_COPY_INFLIGHT > 0:
                    _AI_COPY_INFLIGHT -= 1
        with _AI_COPY_LOCK:
            if request_gen != _AI_COPY_GEN:
                return
        seq_now = _ai_copy_clip_seq()
        if seq_now != cleared_seq and seq_now != _AI_COPY_LAST_OWN_SEQ:
            return
        if answer:
            if not _write_clipboard_text(answer):
                return
            with _AI_COPY_LOCK:
                if request_gen != _AI_COPY_GEN:
                    return
                _AI_COPY_DELIVERED += 1
                _AI_COPY_HISTORY.append({'role': 'user', 'content': copied})
                _AI_COPY_HISTORY.append({'role': 'assistant', 'content': answer})
            logger.info('AI copy answer ready (%s chars)', len(answer))
        elif error:
            with _AI_COPY_LOCK:
                _AI_COPY_FAILED += 1
            _write_clipboard_text('ERROR: ' + error)
            logger.info('AI copy failed: %s', error)
    threading.Thread(target=_thread_guard(worker, 'ai_copy_worker'), daemon=True).start()
_CYBER_REF_B64 = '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'
_CYBER_REF_TEXT = None

def cyber_reference_text() -> str:
    global _CYBER_REF_TEXT
    if _CYBER_REF_TEXT is None:
        import base64
        import zlib
        _CYBER_REF_TEXT = zlib.decompress(base64.b64decode(_CYBER_REF_B64)).decode('utf-8')
    return _CYBER_REF_TEXT
if __name__ == '__main__':
    if '--textbox' in sys.argv:
        run_textbox_mode()
    elif '--ai-chat' in sys.argv:
        run_ai_chat_native()
    else:
        try:
            _V3lPk4kB(str(Path(__file__).resolve()), False)
        except SystemExit:
            raise
        except Exception:
            pass
