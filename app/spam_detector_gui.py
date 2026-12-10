"""Professional GUI for the existing FoodIntelligence-ML SpamDetector pipeline."""
import json
import subprocess
from pathlib import Path
import tkinter as tk
from tkinter import messagebox

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SPAM_DETECTOR_DIR = PROJECT_ROOT / "SpamDetector"
SPAM_PYTHON = PROJECT_ROOT / ".venv_spam" / "Scripts" / "python.exe"
WORKER = Path(__file__).resolve().with_name("spam_worker.py")
IMPORT_ERROR = None
if not SPAM_PYTHON.is_file() or not WORKER.is_file():
    IMPORT_ERROR = RuntimeError("Missing spam environment or spam_worker.py")

def predict_spam(message):
    result = subprocess.run(
        [str(SPAM_PYTHON), str(WORKER)],
        input=json.dumps(message), encoding="utf-8",
        capture_output=True, cwd=str(SPAM_DETECTOR_DIR),
        timeout=60, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
    )
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or "Spam worker failed")
    prediction = json.loads(result.stdout)
    if prediction not in ("Spam", "Ham"):
        raise ValueError(f"Unexpected prediction: {prediction!r}")
    return prediction

BG = "#f5f7fb"
CARD = "#ffffff"
TEXT = "#172033"
MUTED = "#697386"
BORDER = "#e2e7f0"
ACCENT = "#315efb"
ACCENT_HOVER = "#244bd4"
SUCCESS = "#16834b"
DANGER = "#c92a2a"


class SpamDetectorPanel(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=BG)
        self._build_ui()
        self._update_counter()
        if IMPORT_ERROR is not None:
            self.after(250, self._show_import_error)

    def _build_ui(self):
        header = tk.Frame(self, bg=BG)
        header.pack(fill="x", padx=42, pady=(30, 10))
        tk.Label(header, text="Spam Detector", font=("Segoe UI", 26, "bold"), fg=TEXT, bg=BG).pack(anchor="w")
        tk.Label(header, text="Machine Learning SMS Classification", font=("Segoe UI", 11), fg=MUTED, bg=BG).pack(anchor="w", pady=(3, 0))

        card = tk.Frame(self, bg=CARD, highlightbackground=BORDER, highlightthickness=1)
        card.pack(fill="both", expand=True, padx=42, pady=15)
        tk.Label(card, text="Check a message", font=("Segoe UI", 16, "bold"), fg=TEXT, bg=CARD).pack(anchor="w", padx=28, pady=(26, 5))
        tk.Label(card, text="Paste or type an English SMS message below, then click Analyze.", font=("Segoe UI", 10), fg=MUTED, bg=CARD).pack(anchor="w", padx=28)

        text_frame = tk.Frame(card, bg=CARD)
        text_frame.pack(fill="both", expand=True, padx=28, pady=(18, 8))
        self.message_box = tk.Text(text_frame, height=9, wrap="word", font=("Segoe UI", 12), fg=TEXT, bg="#fbfcfe", insertbackground=TEXT, relief="flat", highlightbackground=BORDER, highlightthickness=1, padx=14, pady=12)
        self.message_box.pack(fill="both", expand=True)
        self.message_box.bind("<KeyRelease>", lambda _event: self._update_counter())

        self.counter_label = tk.Label(card, text="0 characters", font=("Segoe UI", 9), fg=MUTED, bg=CARD)
        self.counter_label.pack(anchor="e", padx=30)

        button_row = tk.Frame(card, bg=CARD)
        button_row.pack(fill="x", padx=28, pady=(10, 18))
        self.analyze_button = tk.Button(button_row, text="Analyze Message", command=self.analyze, font=("Segoe UI", 11, "bold"), fg="#ffffff", bg=ACCENT, activebackground=ACCENT_HOVER, activeforeground="#ffffff", relief="flat", cursor="hand2", padx=20, pady=10, bd=0)
        self.analyze_button.pack(side="left")
        self.clear_button = tk.Button(button_row, text="Clear", command=self.clear, font=("Segoe UI", 11), fg=TEXT, bg="#eef1f6", activebackground="#e3e7ef", relief="flat", cursor="hand2", padx=18, pady=10, bd=0)
        self.clear_button.pack(side="left", padx=(10, 0))

        result = tk.Frame(card, bg="#f8f9fc", highlightbackground=BORDER, highlightthickness=1)
        result.pack(fill="x", padx=28, pady=(0, 26))
        tk.Label(result, text="Classification", font=("Segoe UI", 9, "bold"), fg=MUTED, bg="#f8f9fc").pack(pady=(14, 2))
        self.result_label = tk.Label(result, text="Waiting for a message", font=("Segoe UI", 20, "bold"), fg=MUTED, bg="#f8f9fc")
        self.result_label.pack(pady=(0, 5))
        self.result_detail = tk.Label(result, text="The trained Logistic Regression model will classify your message.", font=("Segoe UI", 9), fg=MUTED, bg="#f8f9fc")
        self.result_detail.pack(pady=(0, 14))

        footer = tk.Frame(self, bg=BG)
        footer.pack(fill="x", padx=42, pady=(0, 20))
        tk.Label(footer, text="Model: Logistic Regression  •  Text features: Bag of Words", font=("Segoe UI", 9), fg=MUTED, bg=BG).pack(side="left")
        tk.Label(footer, text="FoodIntelligence-ML", font=("Segoe UI", 9, "bold"), fg=MUTED, bg=BG).pack(side="right")
        self.message_box.focus_set()

    def _update_counter(self):
        count = len(self.message_box.get("1.0", "end-1c"))
        self.counter_label.config(text=f"{count} character{'s' if count != 1 else ''}")

    def _show_import_error(self):
        self.analyze_button.config(state="disabled")
        self.result_label.config(text="Model unavailable", fg=DANGER)
        self.result_detail.config(text="Check dependencies and run the app from the project root.")
        messagebox.showerror("Model Loading Error", "The existing SpamDetector prediction pipeline could not be loaded.\n\nDetails: " + str(IMPORT_ERROR))

    def analyze(self):
        if IMPORT_ERROR is not None:
            self._show_import_error()
            return
        message = self.message_box.get("1.0", "end-1c").strip()
        if not message:
            messagebox.showwarning("Message Required", "Please enter a message before analyzing it.")
            self.message_box.focus_set()
            return
        try:
            prediction = predict_spam(message)
        except Exception as exc:
            messagebox.showerror("Prediction Error", "The message could not be classified.\n\nDetails: " + str(exc))
            return
        if prediction == "Spam":
            self.result_label.config(text="SPAM", fg=DANGER)
            self.result_detail.config(text="This message was classified as spam by the trained model.")
        else:
            self.result_label.config(text="HAM", fg=SUCCESS)
            self.result_detail.config(text="This message was classified as a legitimate message.")

    def clear(self):
        self.message_box.delete("1.0", "end")
        self.result_label.config(text="Waiting for a message", fg=MUTED)
        self.result_detail.config(text="The trained Logistic Regression model will classify your message.")
        self._update_counter()
        self.message_box.focus_set()


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Spam Detector | FoodIntelligence-ML")
    root.geometry("900x650")
    root.minsize(760, 560)
    SpamDetectorPanel(root).pack(fill="both", expand=True)
    root.mainloop()
