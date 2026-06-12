import tkinter as tk
import time
import threading
import keyboard
import random
import json
import os
import sys
import ctypes

# ব্রেকের সময় নির্ধারণ (সেকেন্ডে) - ৬০ মিনিট পর পর ৩ মিনিট ব্রেক
BREAK_DURATION = 180  # ৩ মিনিট ব্রেক (১৮০ সেকেন্ড)
REMINDER_INTERVAL = 3600  # ৬০ মিনিট পর পর (৩৬০০ সেকেন্ড)

def resource_path(relative_path):
    """ .exe ফাইলের ভেতরের ইন্টারনাল মেমোরি পাথ অথবা লোকাল পাথ খুঁজে বের করার ফাংশন """
    try:
        # PyInstaller যখন ফাইল এক্সট্রাক্ট করে সাময়িক ফোল্ডারে রাখে (_MEIPASS)
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)

# কারেন্ট ওয়ার্কিং ডিরেক্টরি সেট করা
os.chdir(os.path.dirname(os.path.abspath(sys.argv[0] if getattr(sys, 'frozen', False) else __file__)))

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

class EyeCareReminder:
    def __init__(self):
        self.root = None
        self.msg_label = None
        self.arabic_label = None
        self.pronounce_label = None 
        self.bangla_label = None
        self.countdown_label = None
        self.remaining_time = BREAK_DURATION
        self.quran_ayats = []
        
        self.load_ayats_database()
        self.start_timer_thread()

    def load_ayats_database(self):
        # resource_path ব্যবহারের ফলে .exe ফাইলের ভেতর থেকেই জেসন ফাইল লোড হবে
        json_path = resource_path('ayats_db.json')
        try:
            with open(json_path, 'r', encoding='utf-8') as file:
                self.quran_ayats = json.load(file)
        except Exception:
            # ডাটাবেস ফাইল কোনো কারণে মিসিং হলে ব্যাকআপ আয়াত
            self.quran_ayats = [{
                "arabic": "فَإِنَّ مَعَ الْعُسْرِ يُسْرًا",
                "pronunciation": "ফা ইন্না মা’আল ‘উছরি ইউছরা।",
                "bangla": "নিশ্চয় কষ্টের সাথেই স্বস্তি রয়েছে।\n[সূরা আশ-শারহ: ৫]"
            }]

    def start_timer_thread(self):
        def loop():
            while True:
                time.sleep(REMINDER_INTERVAL)
                self.show_reminder()
        threading.Thread(target=loop, daemon=True).start()

    def block_keys(self):
        try:
            for key in ['alt+f4', 'win', 'tab', 'escape']:
                keyboard.block_key(key)
        except:
            pass

    def unblock_keys(self):
        try:
            keyboard.unhook_all()
        except:
            pass

    def show_reminder(self):
        self.block_keys()
        
        self.root = tk.Tk()
        self.root.title("Eye Care & Quran Reminder")
        self.root.attributes('-fullscreen', True)
        self.root.attributes('-topmost', True)
        self.root.configure(bg='#000000') 
        
        # উইন্ডো আইকন সেট করা
        try:
            icon_path = resource_path('icon.ico')
            self.root.iconbitmap(icon_path)
        except:
            pass
        
        self.root.protocol("WM_DELETE_WINDOW", lambda: None)
        
        # প্রাথমিক ব্রেক মেসেজ
        self.msg_label = tk.Label(
            self.root, 
            text="Take a Break! 💧\n\nচোখ বন্ধ করে বিশ্রাম নিন এবং একটু পানি পান করুন।", 
            font=("Arial", 26, "bold"), 
            bg='#000000', 
            fg='#008080',
            wraplength=1200,
            justify="center"
        )
        self.msg_label.pack(expand=True, pady=(100, 0))
        
        # ৩টি মেইন টেক্সট লেবেল
        self.arabic_label = tk.Label(self.root, text="", font=("Traditional Arabic", 38, "bold"), bg='#000000', fg='#A34A58', wraplength=1200, justify="center")
        self.pronounce_label = tk.Label(self.root, text="", font=("Arial", 20, "bold"), bg='#000000', fg='#D4AF37', wraplength=1200, justify="center")
        self.bangla_label = tk.Label(self.root, text="", font=("Arial", 22, "italic"), bg='#000000', fg='#A0A0A0', justify="center", wraplength=1200)
        
        # কাউন্টডাউন টাইমার লেবেল
        self.countdown_label = tk.Label(
            self.root, 
            text=f"বাকি সময়: {self.remaining_time} সেকেন্ড", 
            font=("Arial", 14), 
            bg='#000000', 
            fg='#2F2F2F'
        )
        self.countdown_label.pack(side="bottom", pady=50)
        
        self.remaining_time = BREAK_DURATION
        self.update_countdown()
        
        self.root.after(7000, self.switch_to_quran)
        self.root.mainloop()

    def switch_to_quran(self):
        if self.msg_label:
            self.msg_label.pack_forget()
            
        self.arabic_label.pack(expand=True, pady=(50, 10))
        self.pronounce_label.pack(expand=True, pady=(10, 10)) 
        self.bangla_label.pack(expand=True, pady=(10, 50))
        
        self.show_random_ayat()

    def show_random_ayat(self):
        if self.root and self.remaining_time > 0 and self.quran_ayats:
            ayat = random.choice(self.quran_ayats)
            self.arabic_label.config(text=ayat["arabic"])
            
            pronunciation_text = ayat.get("pronunciation", "")
            self.pronounce_label.config(text=pronunciation_text)
            
            self.bangla_label.config(text=ayat["bangla"])
            
            self.root.after(18000, self.show_random_ayat)

    def update_countdown(self):
        if self.remaining_time > 0:
            self.countdown_label.config(text=f"বাকি সময়: {self.remaining_time} সেকেন্ড")
            self.remaining_time -= 1
            self.root.after(1000, self.update_countdown)
        else:
            self.unblock_keys()
            self.root.destroy()

if __name__ == "__main__":
    if is_admin():
        reminder = EyeCareReminder()
        while True:
            time.sleep(1)
    else:
        # .exe রান করার সময় উইন্ডোজের প্রম্পট অ্যাডমিন পারমিশন হ্যান্ডেল করার জন্য
        ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(sys.argv), None, 1)