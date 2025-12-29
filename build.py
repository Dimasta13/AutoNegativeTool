#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Скрипт для створення .exe (Windows) та .dmg (Mac) файлів
Запустіть: python build.py --platform windows  або  python build.py --platform mac
"""

import os
import sys
import subprocess
import shutil
import platform
import argparse
from pathlib import Path

# Отримуємо директорію проекту
PROJECT_DIR = Path(__file__).parent.absolute()
SRC_DIR = PROJECT_DIR / "src"
DIST_DIR = PROJECT_DIR / "dist"
BUILD_DIR = PROJECT_DIR / "build"
ASSETS_DIR = PROJECT_DIR / "build_assets"

def clean_old_builds():
    """Видаляємо старі файли збірки"""
    print("🗑️  Очищення старих файлів...")
    for dir_to_remove in [BUILD_DIR, DIST_DIR]:
        if dir_to_remove.exists():
            shutil.rmtree(dir_to_remove)
    print("✅ Очищено")

def build_windows():
    """Створює .exe файл для Windows"""
    print("\n" + "="*50)
    print("🪟 ПОЧАТОК ЗБІРКИ ДЛЯ WINDOWS")
    print("="*50)
    
    clean_old_builds()
    
    print("\n📦 Запуск PyInstaller...")
    
    # Команда для PyInstaller
    cmd = [
        sys.executable,
        "-m",
        "PyInstaller",
        "--onefile",  # Один файл замість папки
        "--windowed",  # Прибрати консольне вікно
        "--name=AutoNegativeTool",  # Назва програми
        "--icon=" + str(ASSETS_DIR / "icon.ico"),  # Іконка (якщо існує)
        f"--add-data={SRC_DIR}/config.py:.",  # Додати конфіг файл
        "--hidden-import=playwright",  # Укажіть всі приховані імпорти
        str(SRC_DIR / "main.py")
    ]
    
    # Видаляємо --icon якщо файлу не існує
    if not (ASSETS_DIR / "icon.ico").exists():
        cmd = [c for c in cmd if not c.startswith("--icon")]
    
    try:
        result = subprocess.run(cmd, check=True, cwd=PROJECT_DIR)
        print("\n✅ .exe файл створено успішно!")
        print(f"📁 Знайдете в: {DIST_DIR}/AutoNegativeTool.exe")
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Помилка при створенні .exe: {e}")
        sys.exit(1)

def build_mac():
    """Створює .dmg файл для Mac"""
    print("\n" + "="*50)
    print("🍎 ПОЧАТОК ЗБІРКИ ДЛЯ MAC")
    print("="*50)
    
    clean_old_builds()
    
    print("\n📦 Запуск PyInstaller...")
    
    # Команда для PyInstaller (Mac версія)
    cmd = [
        sys.executable,
        "-m",
        "PyInstaller",
        "--onefile",
        "--windowed",
        "--name=AutoNegativeTool",
        "--icon=" + str(ASSETS_DIR / "icon.icns"),  # Іконка для Mac
        f"--add-data={SRC_DIR}/config.py:.",
        "--hidden-import=playwright",
        "--osx-bundle-identifier=com.autonegativetool.app",  # Bundle ID для Mac
        str(SRC_DIR / "main.py")
    ]
    
    # Видаляємо --icon якщо файлу не існує
    if not (ASSETS_DIR / "icon.icns").exists():
        cmd = [c for c in cmd if not c.startswith("--icon")]
    
    try:
        result = subprocess.run(cmd, check=True, cwd=PROJECT_DIR)
        print("\n✅ .app файл створено успішно!")
        
        # Тепер створюємо .dmg файл
        print("\n📀 Створення .dmg файлу...")
        
        app_path = DIST_DIR / "AutoNegativeTool.app"
        dmg_name = DIST_DIR / "AutoNegativeTool.dmg"
        
        # Команда для створення .dmg
        dmg_cmd = [
            "hdiutil",
            "create",
            "-volname", "AutoNegativeTool",
            "-srcfolder", str(DIST_DIR),
            "-ov",
            "-format", "UDZO",
            str(dmg_name)
        ]
        
        result = subprocess.run(dmg_cmd, check=True)
        print(f"\n✅ .dmg файл створено успішно!")
        print(f"📁 Знайдете в: {dmg_name}")
        
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Помилка при створенні .dmg: {e}")
        sys.exit(1)

def main():
    """Основна функція"""
    parser = argparse.ArgumentParser(
        description="Зберіть автоматичну програму для Windows або Mac"
    )
    parser.add_argument(
        "--platform",
        choices=["windows", "mac", "all"],
        default="all",
        help="Платформа для збірки (за замовчуванням: all)"
    )
    
    args = parser.parse_args()
    
    print("🚀 АВТОМАТИЧНА ЗБІРКА ПРОГРАМИ AutoNegativeTool")
    print(f"📍 Директорія проекту: {PROJECT_DIR}")
    
    if args.platform == "windows" or args.platform == "all":
        if platform.system() != "Windows":
            print("⚠️  Попередження: Ви на Mac/Linux, але збираєтесь для Windows.")
            print("   PyInstaller буде збирати, але тестування на Windows неможливе.")
        build_windows()
    
    if args.platform == "mac" or args.platform == "all":
        if platform.system() != "Darwin":
            print("⚠️  Попередження: Ви на Windows/Linux, але збираєтесь для Mac.")
            print("   PyInstaller буде збирати, але .dmg можна створити тільки на Mac.")
        build_mac()
    
    print("\n" + "="*50)
    print("🎉 ЗБІРКА ЗАВЕРШЕНА!")
    print("="*50)

if __name__ == "__main__":
    main()
