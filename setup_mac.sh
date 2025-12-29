#!/bin/bash
# 🚀 АВТОМАТИЧНИЙ СКРИПТ ПІДГОТОВКИ (для Mac)
# Скопіюйте весь текст і вставьте в Термінал

echo "🚀 АВТОМАТИЧНА ПІДГОТОВКА AutoNegativeTool"
echo "============================================"

# Перехід до папки проекту
cd "/Users/user/Documents/TechQC projects/AutoNegativeToolProd" || exit 1

echo "✅ Папка коректна"

# Встановлення залежностей
echo "📦 Встановлення бібліотек (1 із 2)..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ playwright і pyinstaller встановлені"
else
    echo "❌ Помилка при встановленні. Спробуйте:"
    echo "sudo pip3 install -r requirements.txt"
    exit 1
fi

# Встановлення Chromium
echo "🌐 Встановлення Chromium (2 із 2)..."
python3 -m playwright install chromium

if [ $? -eq 0 ]; then
    echo "✅ Chromium встановлений"
else
    echo "❌ Помилка при встановленні Chromium"
    exit 1
fi

echo ""
echo "============================================"
echo "🎉 ПІДГОТОВКА ЗАВЕРШЕНА!"
echo "============================================"
echo ""
echo "Теперь ви можете:"
echo "1. Тестувати програму:"
echo "   python src/main.py"
echo ""
echo "2. Створити .dmg (для Mac):"
echo "   python build.py --platform mac"
echo ""
echo "3. Створити .exe (на Windows-машині):"
echo "   python build.py --platform windows"
echo ""
