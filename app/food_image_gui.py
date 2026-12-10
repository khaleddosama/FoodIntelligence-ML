"""Standalone fruit classification screen, reusable in a future dashboard."""
import sys
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from food_image_classification.predict import predict_image

BG, CARD, TEXT, MUTED, ACCENT = '#f5f7fb', '#ffffff', '#172033', '#697386', '#315efb'

class FoodImagePanel(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=BG)
        self.path = None
        self.photo = None
        def label(parent, text, size=11, color=TEXT, bold=False, bg=CARD):
            return tk.Label(parent, text=text, bg=bg, fg=color, font=('Segoe UI',size,'bold' if bold else 'normal'))
        label(self,'Food Image Classification',26,bold=True,bg=BG).pack(anchor='w',padx=36,pady=(25,0))
        label(self,'Identify one of five fruit categories using machine learning.',11,MUTED,bg=BG).pack(anchor='w',padx=36,pady=(4,16))
        body=tk.Frame(self,bg=BG); body.pack(fill='both',expand=True,padx=36)
        body.columnconfigure(0,weight=1); body.columnconfigure(1,weight=1); body.rowconfigure(0,weight=1)
        left=tk.Frame(body,bg=CARD,highlightbackground='#e2e7f0',highlightthickness=1); left.grid(row=0,column=0,sticky='nsew',padx=(0,8))
        right=tk.Frame(body,bg=CARD,highlightbackground='#e2e7f0',highlightthickness=1); right.grid(row=0,column=1,sticky='nsew',padx=(8,0))
        label(left,'01  /  Upload image',15,bold=True).pack(anchor='w',padx=20,pady=18)
        self.preview=tk.Label(left,text='No image selected',bg='#eef1f6',fg=MUTED,font=('Segoe UI',12)); self.preview.pack(fill='both',expand=True,padx=20,pady=(0,12))
        self.filename=label(left,'JPG, PNG or WEBP',10,MUTED); self.filename.pack(pady=4)
        tk.Button(left,text='Choose Image',command=self.choose,bg=ACCENT,fg='white',relief='flat',font=('Segoe UI',11,'bold'),pady=9).pack(fill='x',padx=20,pady=(8,20))
        label(right,'02  /  Classification result',15,bold=True).pack(anchor='w',padx=20,pady=18)
        self.result=label(right,'Ready to classify',23,bold=True); self.result.pack(pady=(35,8))
        self.score=label(right,'Upload an image to begin.',11,MUTED); self.score.pack(pady=8)
        label(right,'Supported categories',11,bold=True).pack(pady=(25,5))
        label(right,'Apple  /  Avocado  /  Banana\nOrange  /  Pear',11,MUTED).pack(pady=5)
        self.run=tk.Button(right,text='Classify Image',command=self.classify,bg=ACCENT,fg='white',relief='flat',font=('Segoe UI',11,'bold'),pady=9,state='disabled'); self.run.pack(side='bottom',fill='x',padx=20,pady=(0,20))
        tk.Button(right,text='Clear',command=self.clear,bg='#eef1f6',fg=TEXT,relief='flat',pady=7).pack(side='bottom',fill='x',padx=20,pady=8)
        label(self,'Logistic Regression  |  HOG features  |  Best suited to isolated fruit images',10,MUTED,bg=BG).pack(pady=18)
    def choose(self):
        path=filedialog.askopenfilename(filetypes=[('Images','*.jpg *.jpeg *.png *.webp'),('All files','*.*')])
        if not path: return
        try:
            with Image.open(path) as source: img=source.convert('RGB')
            img.thumbnail((300,250)); photo=ImageTk.PhotoImage(img)
        except Exception as exc:
            messagebox.showerror('Invalid image','Choose a real JPG, PNG or WEBP image. Git LFS pointer files are not images.\n'+str(exc)); return
        self.path=path; self.photo=photo; self.preview.config(image=photo,text=''); self.filename.config(text=Path(path).name[:42]); self.result.config(text='Ready to classify',fg=TEXT); self.score.config(text='Click Classify Image.'); self.run.config(state='normal')
    def classify(self):
        if not self.path: return
        try:
            name,score=predict_image(self.path)
            self.result.config(text=name,fg='#16834b'); self.score.config(text=f'Model probability: {score:.1%}')
        except Exception as exc: messagebox.showerror('Classification failed',str(exc))
    def clear(self):
        self.path=None; self.preview.config(image='',text='No image selected'); self.photo=None; self.filename.config(text='JPG, PNG or WEBP'); self.result.config(text='Ready to classify',fg=TEXT); self.score.config(text='Upload an image to begin.'); self.run.config(state='disabled')

if __name__=='__main__':
    root=tk.Tk(); root.title('Food Image | FoodIntelligence-ML'); root.geometry('900x620'); root.minsize(760,560); FoodImagePanel(root).pack(fill='both',expand=True); root.mainloop()
