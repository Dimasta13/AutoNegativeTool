# --- КОНФІГУРАЦІЯ ПРОГРАМИ ---
import os
import platform
from pathlib import Path

# Визначення операційної системи
IS_WINDOWS = platform.system() == "Windows"
IS_MAC = platform.system() == "Darwin"
IS_LINUX = platform.system() == "Linux"

# Папка користувача залежно від ОС
if IS_WINDOWS:
    PROFILE_BASE = os.path.expanduser("~\\Documents")
elif IS_MAC:
    PROFILE_BASE = os.path.expanduser("~/Documents")
else:
    PROFILE_BASE = os.path.expanduser("~/.local/share")

CHROME_PROFILE_PATH = os.path.join(PROFILE_BASE, "AutoNegativeTool_ChromeProfile")

# Функція для знаходження Chrome на будь-якій платформі
def get_chrome_path():
    """Повертає шлях до Chrome залежно від ОС."""
    if IS_WINDOWS:
        # Windows: Chrome зазвичай в Program Files
        potential_paths = [
            "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
            "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe",
            os.path.expanduser("~\\AppData\\Local\\Google\\Chrome\\Application\\chrome.exe"),
        ]
    elif IS_MAC:
        # Mac: у Applications папці
        potential_paths = [
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        ]
    else:
        # Linux
        potential_paths = [
            "/usr/bin/chromium",
            "/usr/bin/chromium-browser",
            "/usr/bin/google-chrome",
        ]
    
    for path in potential_paths:
        if os.path.exists(path):
            return path
    
    return None  # Chrome не знайдено

# URLs для основних сайтів (можна легко змінювати)
URLS = {
    "solidgate": "https://hub.solidgate.com/payments/order",
    "solidgate_blacklist": "https://hub.solidgate.com/fraud-prevention/pass-reject-list",
    "paycore_firewall": "https://dashboard.paycore.io/firewall/lists/ls_YdGY79p5FndQKSl8",
}

# Налаштування видимості вікна
DEBUG_MODE = False  # Встановити True, щоб бачити браузер
WINDOW_ALWAYS_ON_TOP = True

# Налаштування для PyInstaller
APP_NAME = "AutoNegativeTool"
APP_VERSION = "1.0.0"
