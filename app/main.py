"""Single-window dashboard for FoodIntelligence-ML."""
import tkinter as tk
from tkinter import messagebox
from importlib import import_module

BG = '#f5f7fb'
NAV = '#172033'
ACCENT = '#315efb'

class Dashboard(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('FoodIntelligence-ML | Dashboard')
        self.geometry('1180x740')
        self.minsize(1000, 650)
        self.configure(bg=BG)
        self.panels = {}
        self.buttons = {}
        self.active = None
        sidebar = tk.Frame(self, bg=NAV, width=220)
        sidebar.pack(side='left', fill='y'); sidebar.pack_propagate(False)
        tk.Label(sidebar, text='FOOD INTELLIGENCE', bg=NAV, fg='white', font=('Segoe UI',12,'bold')).pack(anchor='w', padx=18, pady=(30,4))
        tk.Label(sidebar, text='ML WORKSPACE', bg=NAV, fg='#aab7ce', font=('Segoe UI',9)).pack(anchor='w', padx=18, pady=(0,35))
        for key, title in [('home','Overview'), ('image','Food Image'), ('spam','Spam Detector'), ('price','Food Price')]:
            button = tk.Button(sidebar, text=title, anchor='w', padx=18, pady=13, bg=NAV, fg='white', activebackground=ACCENT, activeforeground='white', relief='flat', bd=0, font=('Segoe UI',11), command=lambda k=key:self.show(k))
            button.pack(fill='x', padx=10, pady=3); self.buttons[key]=button
        tk.Label(sidebar,text='3 modules available',justify='left',bg=NAV,fg='#aab7ce',font=('Segoe UI',10)).pack(side='bottom',anchor='w',padx=18,pady=24)
        self.content = tk.Frame(self,bg=BG); self.content.pack(side='left',fill='both',expand=True)
        self.show('home')

    def info_panel(self, price=False):
        frame=tk.Frame(self.content,bg=BG)
        tk.Label(frame,text='Food Price Prediction' if price else 'FoodIntelligence-ML',font=('Segoe UI',26,'bold'),bg=BG,fg=NAV).pack(anchor='w',padx=36,pady=(32,8))
        tk.Label(frame,text='Model and preprocessing artifacts pending.' if price else 'One workspace for your machine learning tools.',font=('Segoe UI',12),bg=BG,fg='#697386').pack(anchor='w',padx=36,pady=(0,24))
        items=[('Food Price','Pending: trained model and preprocessing artifacts are not available.',None)] if price else [('Food Image Classification','Identify five fruit categories from an uploaded image.','image'),('Spam Detector','Classify English SMS messages as spam or ham.','spam'),('Food Price Prediction','Estimate historical food prices in India.','price')]
        for title,desc,key in items:
            card=tk.Frame(frame,bg='white',highlightbackground='#e2e7f0',highlightthickness=1); card.pack(fill='x',padx=36,pady=8)
            tk.Label(card,text=title,font=('Segoe UI',16,'bold'),bg='white',fg=NAV).pack(anchor='w',padx=20,pady=(16,4))
            tk.Label(card,text=desc,font=('Segoe UI',11),bg='white',fg='#697386',wraplength=600,justify='left').pack(anchor='w',padx=20,pady=(0,12))
            if key: tk.Button(card,text='Open module',command=lambda k=key:self.show(k),bg=ACCENT,fg='white',relief='flat',padx=15,pady=7).pack(anchor='w',padx=20,pady=(0,16))
        return frame

    def show(self,key):
        if key==self.active: return
        if key not in self.panels:
            try:
                if key=='image': panel=import_module('food_image_gui').FoodImagePanel(self.content)
                elif key=='spam': panel=import_module('spam_detector_gui').SpamDetectorPanel(self.content)
                elif key=='price': panel=import_module('food_price_gui').FoodPricePanel(self.content)
                else: panel=self.info_panel()
            except Exception as exc:
                messagebox.showerror('Module unavailable',str(exc),parent=self); return
            self.panels[key]=panel
        if self.active: self.panels[self.active].pack_forget()
        self.panels[key].pack(fill='both',expand=True)
        self.active=key
        for name,button in self.buttons.items(): button.configure(bg=ACCENT if name==key else NAV)

if __name__=='__main__':
    Dashboard().mainloop()
