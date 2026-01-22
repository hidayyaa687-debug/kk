import sys
import os
import time
import datetime
import tkinter as tk
import threading
from PIL import Image, ImageTk, ImageDraw

class OverpoweredLock:
    def __init__(self):
        self.correct_pin = "1234"  # GANTI PIN KAMU DI SINI
        self.root = tk.Tk()
        self.setup_window()
        self.setup_ui()
        self.start_protection()
        
    def setup_window(self):
        # Fullscreen dan selalu di atas
        self.root.attributes('-fullscreen', True)
        self.root.attributes('-topmost', True)
        self.root.config(bg='black', cursor='none')
        self.root.overrideredirect(True)
        
        # Block semua cara menutup window
        self.root.protocol("WM_DELETE_WINDOW", lambda: None)
        self.root.bind_all("<Alt-F4>", lambda e: "break")
        self.root.bind_all("<Escape>", lambda e: "break")
        self.root.bind_all("<Control-c>", lambda e: "break")
        self.root.bind_all("<Control-w>", lambda e: "break")
        self.root.bind_all("<Control-q>", lambda e: "break")
        self.root.bind_all("<F4>", lambda e: "break")
        
    def setup_ui(self):
        main_frame = tk.Frame(self.root, bg='black')
        main_frame.pack(expand=True, fill='both')
        
        content_frame = tk.Frame(main_frame, bg='black')
        content_frame.place(relx=0.5, rely=0.5, anchor='center')
        
        # Logo sederhana
        img = Image.new('RGB', (150, 150), color='black')
        d = ImageDraw.Draw(img)
        d.rectangle([20, 20, 130, 130], fill='red', outline='white', width=2)
        d.text((35, 60), "LOCKED", fill='white')
        
        photo = ImageTk.PhotoImage(img)
        lbl = tk.Label(content_frame, image=photo, bg='black')
        lbl.image = photo
        lbl.pack(pady=10)
        
        # TEKS HACKED BY LORD-OF-PHANTOM - WARNA PUTIH
        tk.Label(content_frame, text="HACKED BY LORD-OF-PHANTOM", 
                font=('Courier', 18, 'bold'), fg='white', bg='black').pack(pady=5)
        
        # TEKS JEPANG - WARNA PUTIH  
        tk.Label(content_frame, text="AES-256 でロックされました", 
                font=('Courier', 16, 'bold'), fg='white', bg='black').pack(pady=5)
        
        tk.Label(content_frame, text="SYSTEM LOCKED", 
                font=('Courier', 36, 'bold'), fg='red', bg='black').pack(pady=10)
        
        tk.Label(content_frame, text="ENTER PIN TO UNLOCK", 
                font=('Courier', 14), fg='white', bg='black').pack(pady=5)
        
        # === PIN ENTRY DENGAN BINTANG DAN PASTI BISA DI ENTER ===
        self.pin_entry = tk.Entry(content_frame, font=('Courier', 24), 
                                bg='#1a1a1a', fg='lime', 
                                justify='center', width=10,
                                show='*',  # INI YANG BUAT JADI BINTANG
                                insertbackground='lime',
                                bd=2, relief='solid')
        self.pin_entry.pack(pady=25, padx=40)
        self.pin_entry.focus_force()
        
        # Bind ENTER dengan cara yang pasti bekerja
        self.pin_entry.bind('<Return>', lambda e: self.check_pin())  # Enter di keyboard
        self.pin_entry.bind('<KP_Enter>', lambda e: self.check_pin())  # Enter di numpad
        
        # Juga bind global ENTER untuk jaga-jaga
        self.root.bind('<Return>', lambda e: self.check_pin())
        self.root.bind('<KP_Enter>', lambda e: self.check_pin())
        
        # Status label
        self.status_var = tk.StringVar(value="Type PIN and press ENTER")
        tk.Label(content_frame, textvariable=self.status_var, 
                font=('Courier', 10), fg='gray', bg='black').pack(pady=8)
        
        # Time display
        self.time_label = tk.Label(main_frame, font=('Courier', 12), fg='white', bg='black')
        self.time_label.place(x=20, y=20)
        self.update_time()
        
        self.footer_label = tk.Label(main_frame, text="© 2025 LORD-OF-PHANTOM | UNBREAKABLE SYSTEM", 
                                   font=('Courier', 10), fg='gray', bg='black')
        self.footer_label.place(relx=0.5, rely=0.95, anchor='center')
        
    def update_time(self):
        self.time_label.config(text=datetime.datetime.now().strftime("%Y-%m-%d | %H:%M:%S"))
        self.root.after(1000, self.update_time)
        
    def check_pin(self):
        """Fungsi yang dipanggil saat ENTER ditekan"""
        pin = self.pin_entry.get().strip()
        print(f"PIN entered: {pin}")  # Debug log
        
        if pin == self.correct_pin:
            self.status_var.set("✓ PIN CORRECT! UNLOCKING...")
            self.pin_entry.config(fg='green')
            self.root.update()
            time.sleep(1)
            self.unlock_system()
        else:
            self.status_var.set("✗ WRONG PIN! Try again")
            self.root.bell()
            self.shake_window()
            self.pin_entry.delete(0, tk.END)
            self.root.after(500, lambda: self.pin_entry.focus_force())
    
    def shake_window(self):
        original_x = self.root.winfo_x()
        original_y = self.root.winfo_y()
        
        for _ in range(3):
            self.root.geometry(f"+{original_x+15}+{original_y+15}")
            self.root.update()
            time.sleep(0.03)
            self.root.geometry(f"+{original_x-15}+{original_y-15}")
            self.root.update()
            time.sleep(0.03)
        
        self.root.geometry(f"+{original_x}+{original_y}")
    
    def unlock_system(self):
        print("System unlocked!")  # Debug log
        try:
            self.root.destroy()
        except:
            pass
        sys.exit(0)
    
    def force_focus(self):
        """Paksa focus ke PIN entry setiap 50ms - INI YANG BUAT BISA DIINPUT"""
        try:
            if self.root.winfo_exists():
                self.root.attributes('-topmost', True)
                self.root.focus_force()
                self.pin_entry.focus_force()
        except:
            pass
        finally:
            self.root.after(50, self.force_focus)
    
    def prevent_minimize(self):
        """Cegah window di-minimize"""
        try:
            if self.root.winfo_exists():
                if self.root.state() == 'iconic':
                    self.root.deiconify()
                if not self.root.attributes('-fullscreen'):
                    self.root.attributes('-fullscreen', True)
        except:
            pass
        finally:
            self.root.after(100, self.prevent_minimize)
    
    def start_protection(self):
        """Mulai semua proteksi tapi tidak mengganggu input PIN"""
        self.force_focus()
        self.prevent_minimize()
        
    def run(self):
        # Hide console di Windows
        if os.name == 'nt':
            try:
                import ctypes
                ctypes.windll.kernel32.SetConsoleTitleW("System Service")
                hwnd = ctypes.windll.kernel32.GetConsoleWindow()
                if hwnd:
                    ctypes.windll.user32.ShowWindow(hwnd, 0)  # SW_HIDE
            except:
                pass
        
        print("Lockscreen started - PIN field ready for input")  # Debug log
        self.root.mainloop()

if __name__ == "__main__":
    app = OverpoweredLock()
    app.run()