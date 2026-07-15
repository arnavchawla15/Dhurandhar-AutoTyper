# 🤖 Dhurandhar AutoTyper

> **Simulate human typing — at any speed.**  
> A licensed desktop auto-typer with human-like behaviour, built with Python & Tkinter.

---

## ✨ Features

- 🧠 **Human-like typing simulation** — randomised delays, occasional micro-pauses, just like a real person
- ⚡ **4 speed modes** — Slow, Medium, Fast, and Blazing
- ⏳ **Configurable countdown** — gives you time to click your target field before typing starts
- 🪟 **Mini & Full mode** — compact floating overlay or full-size window, switch on the fly
- 📌 **Always on top** — stays visible above every other window
- 🔑 **Built-in license system** — SHA-256 key validation with persistent activation
- 🛑 **Emergency stop** — move mouse to the top-left corner to instantly abort
- 🖥️ **Cross-platform** — runs on macOS and Windows via Python

---

## 📸 Preview

| Full Mode | Mini Mode |
|-----------|-----------|
| Paste text, set speed, hit Start | Compact floating overlay |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.9 or higher
- pip

### Installation

```bash
# Clone the repo
git clone https://github.com/arnavchawla15/Dhurandhar-AutoTyper.git
cd Dhurandhar-AutoTyper

# Install dependencies
pip install pyautogui
```

### Run

```bash
python autotyper.py
```

On first launch you'll be prompted for a **license key**.

---

## 🔑 License Key System

Keys are generated using `keygen.py`:

```bash
python keygen.py        # Generate 1 key
python keygen.py 10     # Generate 10 keys
```

Each key is a 20-character alphanumeric code validated with SHA-256 — no internet connection required.

---

## 📦 Building a Standalone App

### macOS (.app bundle)

```bash
bash build.sh
```

The app will be output to `dist/Dhurandhar Autotyper`.  
After first launch on macOS, go to:  
**System Settings → Privacy & Security → Accessibility** → add and enable the app.

### Windows (.exe)

```bash
pip install pyinstaller
pyinstaller --name "Dhurandhar Autotyper" --windowed --onefile --clean autotyper.py
```

The `.exe` will be in the `dist/` folder.

---

## 🛠️ How It Works

1. Paste your text into the app
2. Choose your speed and options
3. Hit **Start** — you have a configurable countdown (default 3s) to click your target field
4. The app types each character individually using `pyautogui`, mimicking real keystrokes
5. Hit **Stop** or trigger the failsafe (mouse to top-left) to abort at any time

---

## 📁 Project Structure

```
Dhurandhar-AutoTyper/
├── autotyper.py     # Main application
├── keygen.py        # License key generator
├── build.sh         # macOS build script
└── README.md
```

---

## ⚠️ Disclaimer

This tool is intended for legitimate use cases such as accessibility assistance, testing, and automation of your own workflows. Do not use it to violate any platform's terms of service.

---

## 👤 Author

**Arnav Chawla**  
[GitHub](https://github.com/arnavchawla15)

---

*Built with Python, Tkinter & pyautogui.*
