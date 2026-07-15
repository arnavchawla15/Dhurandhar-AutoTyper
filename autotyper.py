import tkinter as tk
from tkinter import scrolledtext
import threading
import time
import random
import sys
import os
import hashlib
import json
import subprocess

try:
    import pyautogui
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pyautogui"])
    import pyautogui

pyautogui.PAUSE = 0
pyautogui.FAILSAFE = True

# ── License config ────────────────────────────────────────────────────────────
SECRET_SALT = "Dhurandhar-autotyper-heheheheheproject2026-NGIS"
ACTIVATION_FILE = os.path.expanduser("~/.dhurandhar_activation")


def validate_key(key: str) -> bool:
    key = key.strip().upper().replace("-", "")
    if len(key) != 20:
        return False
    prefix = key[:8]
    expected_hash = hashlib.sha256(f"{SECRET_SALT}{prefix}".encode()).hexdigest()[:12].upper()
    return key[8:] == expected_hash


def is_activated() -> bool:
    if not os.path.exists(ACTIVATION_FILE):
        return False
    try:
        with open(ACTIVATION_FILE, "r") as f:
            data = json.load(f)
        stored = data.get("token", "")
        expected = hashlib.sha256(f"{SECRET_SALT}-activated".encode()).hexdigest()
        return stored == expected
    except Exception:
        return False


def save_activation():
    token = hashlib.sha256(f"{SECRET_SALT}-activated".encode()).hexdigest()
    with open(ACTIVATION_FILE, "w") as f:
        json.dump({"token": token}, f)


# ── Activation screen ─────────────────────────────────────────────────────────
class ActivationScreen:
    def __init__(self, root, on_success):
        self.root = root
        self.on_success = on_success
        self.root.title("Dhurandhar Autotyper — Activate")
        self.root.geometry("440x290")
        self.root.resizable(False, False)
        self.root.configure(bg="#0f0f17")
        self.root.attributes("-topmost", True)
        self.build_ui()

    def build_ui(self):
        tk.Label(self.root, text="Dhurandhar Autotyper",
                 font=("Helvetica Neue", 20, "bold"),
                 bg="#0f0f17", fg="#ffffff").pack(pady=(30, 4))

        tk.Label(self.root, text="Enter your license key to activate",
                 font=("Helvetica Neue", 12), bg="#0f0f17", fg="#7777aa").pack()

        self.key_var = tk.StringVar()
        entry = tk.Entry(self.root, textvariable=self.key_var,
                         font=("Menlo", 14), bg="#1a1a2e", fg="#e0e0ff",
                         insertbackground="#7777ff", relief="flat",
                         bd=10, width=24, justify="center")
        entry.pack(pady=20)
        entry.focus()
        entry.bind("<Return>", lambda e: self.check_key())

        tk.Button(self.root, text="Activate",
                  font=("Helvetica Neue", 13, "bold"),
                  bg="#5555ff", fg="#ffffff", activebackground="#7777ff",
                  relief="flat", padx=30, pady=10, cursor="hand2",
                  command=self.check_key).pack()

        self.status_var = tk.StringVar(value="")
        tk.Label(self.root, textvariable=self.status_var,
                 font=("Helvetica Neue", 11), bg="#0f0f17", fg="#ff4466").pack(pady=8)

    def check_key(self):
        key = self.key_var.get()
        if validate_key(key):
            save_activation()
            self.on_success()
        else:
            self.status_var.set("❌  Invalid key. Please check and try again.")
            self.key_var.set("")


# ── Main app ──────────────────────────────────────────────────────────────────
class AutoTyper:
    def __init__(self, root):
        self.root = root
        self.root.title("Dhurandhar Autotyper")
        self.root.configure(bg="#0f0f17")
        self.root.resizable(False, False)

        # Always on top
        self.root.attributes("-topmost", True)

        # Dragging state
        self._drag_x = 0
        self._drag_y = 0

        # Mode: False = full, True = mini
        self.mini_mode = False
        self.typing = False

        self.build_full_ui()

    # ── Dragging ──────────────────────────────────────────────────────────────
    def make_draggable(self, widget):
        widget.bind("<ButtonPress-1>", self.on_drag_start)
        widget.bind("<B1-Motion>", self.on_drag_motion)

    def on_drag_start(self, event):
        self._drag_x = event.x_root - self.root.winfo_x()
        self._drag_y = event.y_root - self.root.winfo_y()

    def on_drag_motion(self, event):
        x = event.x_root - self._drag_x
        y = event.y_root - self._drag_y
        self.root.geometry(f"+{x}+{y}")

    # ── Toggle mini/full mode ─────────────────────────────────────────────────
    def toggle_mode(self):
        self.mini_mode = not self.mini_mode
        for w in self.root.winfo_children():
            w.destroy()
        if self.mini_mode:
            self.build_mini_ui()
        else:
            self.build_full_ui()

    # ── Title bar (shared) ────────────────────────────────────────────────────
    def build_titlebar(self, parent):
        bar = tk.Frame(parent, bg="#13132a", cursor="fleur")
        bar.pack(fill="x")
        self.make_draggable(bar)

        title = tk.Label(bar, text="Dhurandhar Autotyper",
                         font=("Helvetica Neue", 11, "bold"),
                         bg="#13132a", fg="#aaaadd", cursor="fleur")
        title.pack(side="left", padx=10, pady=6)
        self.make_draggable(title)

        # Mini/Full toggle button
        self.toggle_btn = tk.Button(
            bar,
            text="⊟" if not self.mini_mode else "⊞",
            font=("Helvetica Neue", 13),
            bg="#13132a", fg="#7777aa",
            activebackground="#1a1a3e", activeforeground="#ffffff",
            relief="flat", bd=0, cursor="hand2",
            command=self.toggle_mode
        )
        self.toggle_btn.pack(side="right", padx=(0, 6), pady=4)

        # Pin indicator
        pin = tk.Label(bar, text="📌", font=("Helvetica Neue", 10),
                       bg="#13132a", fg="#5555aa")
        pin.pack(side="right", padx=2)

    # ── Full UI ───────────────────────────────────────────────────────────────
    def build_full_ui(self):
        self.root.geometry("500x460")

        self.build_titlebar(self.root)

        tk.Label(self.root,
                 text="Paste text below, hit Start, then click your target field.",
                 font=("Helvetica Neue", 10), bg="#0f0f17", fg="#7777aa",
                 wraplength=470).pack(anchor="w", padx=16, pady=(8, 4))

        text_frame = tk.Frame(self.root, bg="#1a1a2e")
        text_frame.pack(padx=16, fill="both", expand=True)

        self.text_area = scrolledtext.ScrolledText(
            text_frame, font=("Menlo", 11), height=10,
            bg="#1a1a2e", fg="#e0e0ff", insertbackground="#7777ff",
            relief="flat", bd=8, wrap="word"
        )
        self.text_area.pack(fill="both", expand=True)

        # Options row
        opts = tk.Frame(self.root, bg="#0f0f17")
        opts.pack(padx=16, pady=8, fill="x")

        tk.Label(opts, text="Speed:", font=("Helvetica Neue", 11),
                 bg="#0f0f17", fg="#aaaacc").grid(row=0, column=0, sticky="w")

        self.speed_var = tk.StringVar(value="Medium")
        m = tk.OptionMenu(opts, self.speed_var, "Slow", "Medium", "Fast", "Blazing")
        m.config(font=("Helvetica Neue", 11), bg="#1a1a2e", fg="#e0e0ff",
                 activebackground="#2a2a4e", relief="flat", bd=0, highlightthickness=0)
        m["menu"].config(bg="#1a1a2e", fg="#e0e0ff", font=("Helvetica Neue", 11))
        m.grid(row=0, column=1, padx=(6, 20))

        self.human_var = tk.BooleanVar(value=True)
        tk.Checkbutton(opts, text="Human-like", variable=self.human_var,
                       font=("Helvetica Neue", 11), bg="#0f0f17", fg="#aaaacc",
                       selectcolor="#1a1a2e", activebackground="#0f0f17",
                       activeforeground="#fff").grid(row=0, column=2, padx=(0, 20))

        tk.Label(opts, text="Countdown:", font=("Helvetica Neue", 11),
                 bg="#0f0f17", fg="#aaaacc").grid(row=0, column=3)
        self.countdown_var = tk.StringVar(value="3")
        tk.Spinbox(opts, from_=1, to=10, textvariable=self.countdown_var,
                   width=3, font=("Helvetica Neue", 11),
                   bg="#1a1a2e", fg="#e0e0ff", buttonbackground="#2a2a4e",
                   relief="flat").grid(row=0, column=4, padx=(6, 0))

        # Buttons
        btn_row = tk.Frame(self.root, bg="#0f0f17")
        btn_row.pack(pady=(0, 10))

        self.start_btn = tk.Button(
            btn_row, text="▶  Start", font=("Helvetica Neue", 12, "bold"),
            bg="#5555ff", fg="#fff", activebackground="#7777ff",
            relief="flat", padx=24, pady=8, cursor="hand2",
            command=self.start_typing)
        self.start_btn.pack(side="left", padx=8)

        self.stop_btn = tk.Button(
            btn_row, text="■  Stop", font=("Helvetica Neue", 12, "bold"),
            bg="#ff4466", fg="#fff", activebackground="#ff6688",
            relief="flat", padx=24, pady=8, cursor="hand2",
            state="disabled", command=self.stop_typing)
        self.stop_btn.pack(side="left", padx=8)

        self.status_var = tk.StringVar(value="Ready.")
        tk.Label(self.root, textvariable=self.status_var,
                 font=("Helvetica Neue", 11), bg="#0f0f17", fg="#5555ff").pack()

        tk.Label(self.root, text="Move mouse to top-left corner to emergency stop.",
                 font=("Helvetica Neue", 9), bg="#0f0f17", fg="#333355").pack(pady=(2, 6))

    # ── Mini UI ───────────────────────────────────────────────────────────────
    def build_mini_ui(self):
        self.root.geometry("320x170")

        self.build_titlebar(self.root)

        # Small text area
        self.text_area = tk.Text(
            self.root, font=("Menlo", 10), height=4,
            bg="#1a1a2e", fg="#e0e0ff", insertbackground="#7777ff",
            relief="flat", bd=8, wrap="word"
        )
        self.text_area.pack(padx=10, fill="both", expand=True, pady=(6, 0))

        # Speed + buttons in one row
        row = tk.Frame(self.root, bg="#0f0f17")
        row.pack(fill="x", padx=10, pady=6)

        self.speed_var = tk.StringVar(value="Medium")
        m = tk.OptionMenu(row, self.speed_var, "Slow", "Medium", "Fast", "Blazing")
        m.config(font=("Helvetica Neue", 10), bg="#1a1a2e", fg="#e0e0ff",
                 activebackground="#2a2a4e", relief="flat", bd=0, highlightthickness=0)
        m["menu"].config(bg="#1a1a2e", fg="#e0e0ff", font=("Helvetica Neue", 10))
        m.pack(side="left", padx=(0, 6))

        self.human_var = tk.BooleanVar(value=True)
        self.countdown_var = tk.StringVar(value="3")

        self.start_btn = tk.Button(
            row, text="▶", font=("Helvetica Neue", 12, "bold"),
            bg="#5555ff", fg="#fff", activebackground="#7777ff",
            relief="flat", padx=12, pady=4, cursor="hand2",
            command=self.start_typing)
        self.start_btn.pack(side="left", padx=4)

        self.stop_btn = tk.Button(
            row, text="■", font=("Helvetica Neue", 12, "bold"),
            bg="#ff4466", fg="#fff", activebackground="#ff6688",
            relief="flat", padx=12, pady=4, cursor="hand2",
            state="disabled", command=self.stop_typing)
        self.stop_btn.pack(side="left", padx=4)

        self.status_var = tk.StringVar(value="Ready.")
        tk.Label(row, textvariable=self.status_var,
                 font=("Helvetica Neue", 10), bg="#0f0f17", fg="#5555ff").pack(side="left", padx=6)

    # ── Typing logic ──────────────────────────────────────────────────────────
    def get_delay(self):
        speeds = {
            "Slow":    (0.12, 0.06),
            "Medium":  (0.05, 0.03),
            "Fast":    (0.02, 0.01),
            "Blazing": (0.008, 0.004),
        }
        return speeds.get(self.speed_var.get(), (0.05, 0.03))

    def start_typing(self):
        text = self.text_area.get("1.0", "end-1c")
        if not text.strip():
            self.status_var.set("⚠️ Nothing to type!")
            return
        self.typing = True
        self.start_btn.config(state="disabled")
        self.stop_btn.config(state="normal")
        threading.Thread(target=self.type_text, args=(text,), daemon=True).start()

    def stop_typing(self):
        self.typing = False

    def type_text(self, text):
        countdown = int(self.countdown_var.get())
        for i in range(countdown, 0, -1):
            if not self.typing:
                return
            self.status_var.set(f"⏳ {i}s...")
            time.sleep(1)

        base_delay, variation = self.get_delay()
        human = self.human_var.get()
        total = len(text)

        for i, char in enumerate(text):
            if not self.typing:
                break
            try:
                pyautogui.write(char, interval=0)
            except Exception:
                try:
                    pyautogui.press(char)
                except Exception:
                    pass

            if human:
                delay = base_delay + random.gauss(0, variation)
                if random.random() < 0.03:
                    delay += random.uniform(0.1, 0.4)
                delay = max(0.005, delay)
            else:
                delay = base_delay

            time.sleep(delay)
            if i % 20 == 0:
                self.root.after(0, lambda i=i: self.status_var.set(f"{i+1}/{total}"))

        self.typing = False
        self.root.after(0, lambda: self.status_var.set("✅ Done!"))
        self.root.after(0, lambda: self.start_btn.config(state="normal"))
        self.root.after(0, lambda: self.stop_btn.config(state="disabled"))


# ── Entry point ───────────────────────────────────────────────────────────────
def launch_app():
    for w in root.winfo_children():
        w.destroy()
    AutoTyper(root)


root = tk.Tk()
# Remove default titlebar so our custom one is used for dragging
root.overrideredirect(True)
# Center on screen
root.update_idletasks()
w, h = 500, 460
x = (root.winfo_screenwidth() - w) // 2
y = (root.winfo_screenheight() - h) // 2
root.geometry(f"{w}x{h}+{x}+{y}")

if is_activated():
    AutoTyper(root)
else:
    root.overrideredirect(False)  # Show normal titlebar for activation screen
    ActivationScreen(root, on_success=lambda: [
        root.overrideredirect(True), launch_app()
    ])

root.mainloop()
