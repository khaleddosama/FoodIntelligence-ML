"""Food price panel with an isolated numeric worker."""
import json
import subprocess
from pathlib import Path
import tkinter as tk
from tkinter import ttk, messagebox

BG, CARD, TEXT, MUTED, ACCENT = "#f5f7fb", "#ffffff", "#172033", "#697386", "#315efb"
ROOT = Path(__file__).resolve().parents[1]
PYTHON = ROOT / ".venv_numeric/Scripts/python.exe"
WORKER = Path(__file__).with_name("food_price_worker.py")
COLS = ["adm1_name", "mkt_name", "cm_name", "um_name"]

def request(payload):
    if not PYTHON.is_file():
        raise RuntimeError("Run Setup.bat to install the Food Price dependencies.")
    result = subprocess.run([str(PYTHON), str(WORKER)], input=json.dumps(payload),
                            encoding="utf-8", capture_output=True, timeout=120,
                            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or "Numeric worker failed")
    return json.loads(result.stdout)

class FoodPricePanel(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=BG)
        models = ROOT / "food_price_prediction" / "models"
        required = ("encoder.pkl", "scaler.pkl", "best_model.pkl")
        missing = [name for name in required if not (models / name).is_file()]
        if missing:
            tk.Label(self, text="Food Price Prediction", font=("Segoe UI", 26, "bold"),
                     bg=BG, fg=TEXT).pack(anchor="w", padx=36, pady=(25, 8))
            tk.Label(
                self,
                text="Copy the team's saved model files into food_price_prediction/models/: "
                     + ", ".join(missing) + ". Restart the dashboard after copying them.",
                justify="left", wraplength=620, bg=BG, fg=MUTED,
                font=("Segoe UI", 11),
            ).pack(anchor="w", padx=36)
            return
        options = request({"action": "options"})
        self.rows = options["rows"]
        self.boxes = []
        def label(parent, text, size=11, color=TEXT, bold=False, bg=CARD):
            return tk.Label(parent, text=text, bg=bg, fg=color,
                            font=("Segoe UI", size, "bold" if bold else "normal"))
        label(self, "Food Price Prediction", 26, bold=True, bg=BG).pack(anchor="w", padx=36, pady=(25, 0))
        label(self, "Estimate historical retail food prices in India.", 11, MUTED, bg=BG).pack(anchor="w", padx=36, pady=(4,16))
        card = tk.Frame(self, bg=CARD, highlightbackground="#e2e7f0", highlightthickness=1)
        card.pack(fill="both", expand=True, padx=36, pady=(0,18))
        card.columnconfigure(0, weight=1)
        card.columnconfigure(1, weight=1)
        label(card, "01  /  Market details", 16, bold=True).grid(row=0,column=0,columnspan=2,sticky="w",padx=22,pady=(20,12))
        for i, name in enumerate(["Region", "Market", "Food", "Unit", "Year"]):
            r,c = 1+2*(i//2),i%2
            label(card,name,11,bold=True).grid(row=r,column=c,sticky="w",padx=22,pady=(4,3))
            box = ttk.Combobox(card,state="readonly",font=("Segoe UI",11))
            box.grid(row=r+1,column=c,sticky="ew",padx=22,pady=(0,10))
            self.boxes.append(box)
            if i<4:
                box.bind("<<ComboboxSelected>>",lambda event,j=i:self.refresh(j+1))
        self.boxes[4]["values"] = list(range(options["min_year"],options["max_year"]+1))
        buttons=tk.Frame(card,bg=CARD)
        buttons.grid(row=7,column=0,columnspan=2,sticky="w",padx=22,pady=10)
        tk.Button(buttons,text="Predict Price",command=self.predict,bg=ACCENT,fg="white",relief="flat",font=("Segoe UI",11,"bold"),padx=18,pady=8).pack(side="left")
        tk.Button(buttons,text="Clear",command=self.clear,bg="#eef1f6",fg=TEXT,relief="flat",padx=18,pady=8).pack(side="left",padx=10)
        result=tk.Frame(card,bg="#f8f9fc",highlightbackground="#e2e7f0",highlightthickness=1)
        result.grid(row=8,column=0,columnspan=2,sticky="ew",padx=22,pady=(4,16))
        label(result,"02  /  Estimated retail price",11,MUTED,True,bg="#f8f9fc").pack(pady=(10,2))
        self.result=label(result,"Ready to predict",23,bold=True,bg="#f8f9fc")
        self.result.pack(pady=(0,4))
        label(result,"KNN regression | Historical estimate, not a live market quote",10,MUTED,bg="#f8f9fc").pack(pady=(0,10))
        self.clear()
    def refresh(self,start):
        for i in range(start,4):
            prefix=[b.get() for b in self.boxes[:i]]
            values=sorted({r[i] for r in self.rows if r[:i]==prefix})
            self.boxes[i]["values"]=values
            self.boxes[i].set("")
        self.result.config(text="Ready to predict",fg=TEXT)
    def clear(self):
        for b in self.boxes:
            b.set("")
        self.refresh(0)
    def predict(self):
        values=[b.get() for b in self.boxes]
        if not all(values):
            messagebox.showwarning("Missing details","Select all five fields.",parent=self)
            return
        data=dict(zip(COLS,values[:4]))
        data["mp_year"]=int(values[4])
        self.result.config(text="Predicting...",fg=MUTED)
        self.update_idletasks()
        try:
            price=request({"action":"predict","data":data})
            self.result.config(text=f"{price:,.2f} INR / {values[3]}",fg="#16834b")
        except Exception as exc:
            self.result.config(text="Prediction failed",fg="#c92a2a")
            messagebox.showerror("Prediction failed",str(exc),parent=self)
