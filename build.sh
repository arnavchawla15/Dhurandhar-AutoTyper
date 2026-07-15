#!/bin/bash
# build.sh — Run this on the MacBook to build Dhurandhar Autotyper.app

echo "📦 Installing dependencies..."
pip3 install pyautogui pyinstaller --quiet

echo "🔨 Building Dhurandhar Autotyper..."
pyinstaller \
  --name "Dhurandhar Autotyper" \
  --windowed \
  --onefile \
  --clean \
  autotyper.py

echo ""
echo "✅ Done! Your app is at:  dist/Dhurandhar Autotyper"
echo ""
echo "📋 Instructions for each buyer:"
echo "   1. System Settings → Privacy & Security → Accessibility"
echo "   2. Add 'Dhurandhar Autotyper' and toggle it ON"
echo "   3. Launch the app and enter their license key"
