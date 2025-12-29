#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Цей файл дозволяє швидко перевірити готовність проекту
Запустіть: python check_setup.py
"""

import os
import sys
from pathlib import Path

def print_section(title):
    """Друкує красиву секцію"""
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}\n")

def check_file(path, description):
    """Перевіряє чи існує файл"""
    exists = Path(path).exists()
    status = "✅" if exists else "❌"
    print(f"{status} {description}: {path}")
    return exists

def check_directory(path, description):
    """Перевіряє чи існує папка"""
    exists = Path(path).is_dir()
    status = "✅" if exists else "❌"
    print(f"{status} {description}: {path}")
    return exists

def main():
    """Основна функція перевірки"""
    
    project_dir = Path(__file__).parent
    
    print("\n" + "🔍 ПЕРЕВІРКА ГОТОВНОСТІ ПРОЕКТУ".center(60))
    print("AutoNegativeTool Setup Validator".center(60))
    
    all_ok = True
    
    # 1. Перевірка структури
    print_section("1️⃣ СТРУКТУРА ПРОЕКТУ")
    
    dirs_to_check = [
        ("src", "Папка з кодом"),
        ("build_assets", "Папка з активами"),
        ("dist", "Папка для готових файлів"),
    ]
    
    for dir_path, desc in dirs_to_check:
        full_path = project_dir / dir_path
        if not check_directory(full_path, desc):
            all_ok = False
    
    # 2. Перевірка основних файлів
    print_section("2️⃣ ОСНОВНІ ФАЙЛА")
    
    files_to_check = [
        ("src/main.py", "Основна програма"),
        ("src/config.py", "Конфіг файл"),
        ("build.py", "Скрипт для компіляції"),
        ("requirements.txt", "Список залежностей"),
    ]
    
    for file_path, desc in files_to_check:
        full_path = project_dir / file_path
        if not check_file(full_path, desc):
            all_ok = False
    
    # 3. Перевірка документації
    print_section("3️⃣ ДОКУМЕНТАЦІЯ")
    
    docs_to_check = [
        ("00_START_HERE.md", "Стартовий гайд"),
        ("README.md", "Детальна інструкція"),
        ("QUICK_START.txt", "Швидкий старт"),
        ("TROUBLESHOOTING.md", "Рішення проблем"),
        ("STRUCTURE_EXPLAINED.md", "Пояснення структури"),
        ("VISUAL_GUIDE.md", "Графічний гайд"),
    ]
    
    for file_path, desc in docs_to_check:
        full_path = project_dir / file_path
        if not check_file(full_path, desc):
            all_ok = False
    
    # 4. Перевірка розмірів файлів
    print_section("4️⃣ РОЗМІРИ ФАЙЛІВ")
    
    for file_path in [project_dir / "src/main.py", project_dir / "src/config.py"]:
        if file_path.exists():
            size_kb = file_path.stat().st_size / 1024
            print(f"  {file_path.name}: {size_kb:.1f} KB")
    
    # 5. Перевірка Python
    print_section("5️⃣ PYTHON ВЕРСІЯ")
    
    print(f"  Python: {sys.version}")
    if sys.version_info >= (3, 7):
        print("  ✅ Версія підходить (мінімум 3.7)")
    else:
        print("  ❌ Потрібна Python 3.7+")
        all_ok = False
    
    # 6. Результат
    print_section("РЕЗУЛЬТАТ")
    
    if all_ok:
        print("  ✅ ВСЕ ГОТОВО!")
        print("\n  Далі запустіть:")
        print("  1. pip install -r requirements.txt")
        print("  2. python -m playwright install chromium")
        print("  3. python src/main.py (для тестування)")
        print("  4. python build.py --platform mac (для компіляції)")
        print("\n  Або прочитайте: 00_START_HERE.md")
    else:
        print("  ❌ ЧОС НЕ ТАК")
        print("\n  Перевірте помилки вище і спробуйте ще раз")
    
    print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    main()
