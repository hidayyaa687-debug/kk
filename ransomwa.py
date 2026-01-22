import sys
import os
import time
import datetime
import tkinter as tk
import threading
import random
from PIL import Image, ImageTk, ImageDraw, ImageFilter

class NightmareLock:
    def __init__(self):
        self.correct_pin = "1234"  # GANTI PIN KAMU DI SINI
        self.victim_name = "USER"  # GANTI NAMA KORBAN
        self.files_encrypted = 1489
        self.countdown_seconds = 3600  # 1 jam
        self.shake_intensity = 20
        
        self.root = tk.Tk()
        self.setup_window()
        self.create_cyber_background()
        self.setup_ui()
        self.start_protection()
        self.start_countdown()
        self.start_glitch_effects()
        
    def setup_window(self):
        # Fullscreen dan selalu di atas - mode darurat
        self.root.attributes('-fullscreen', True)
        self.root.attributes('-topmost', True)
        self.root.config(bg='#000000', cursor='none')
        self.root.overrideredirect(True)
        
        # Block semua cara menutup window - level nuklir
        self.root.protocol("WM_DELETE_WINDOW", lambda: self.trigger_nuclear_protocol())
        self.root.bind_all("<Alt-F4>", lambda e: self.activate_emergency_lockdown())
        self.root.bind_all("<Escape>", lambda e: self.activate_emergency_lockdown())
        self.root.bind_all("<Control-c>", lambda e: self.activate_emergency_lockdown())
        self.root.bind_all("<Control-w>", lambda e: self.activate_emergency_lockdown())
        self.root.bind_all("<Control-q>", lambda e: self.activate_emergency_lockdown())
        self.root.bind_all("<F4>", lambda e: self.activate_emergency_lockdown())
        self.root.bind_all("<Button>", lambda e: "break")
        self.root.bind_all("<Motion>", lambda e: "break")
        
    def create_cyber_background(self):
        """Buat background hacker dengan grid dan kode berjalan"""
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        # Buat background dengan grid
        bg_img = Image.new('RGB', (screen_width, screen_height), color='#000000')
        draw = ImageDraw.Draw(bg_img)
        
        # Gambar grid hijau
        for x in range(0, screen_width, 20):
            draw.line([(x, 0), (x, screen_height)], fill='#003300', width=1)
        for y in range(0, screen_height, 20):
            draw.line([(0, y), (screen_width, y)], fill='#003300', width=1)
        
        # Tambahkan kode acak di background
        for _ in range(50):
            x = random.randint(0, screen_width)
            y = random.randint(0, screen_height)
            code = ''.join(random.choice('0123456789ABCDEF') for _ in range(8))
            draw.text((x, y), code, fill='#006600', font=None)
        
        # Tambahkan efek glitch
        bg_img = bg_img.filter(ImageFilter.GaussianBlur(0.5))
        
        self.bg_photo = ImageTk.PhotoImage(bg_img)
        self.bg_label = tk.Label(self.root, image=self.bg_photo, bg='#000000')
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        
    def setup_ui(self):
        main_frame = tk.Frame(self.root, bg='#000000', bd=0)
        main_frame.pack(expand=True, fill='both')
        
        # Header dengan efek blinking
        header_frame = tk.Frame(main_frame, bg='#000000')
        header_frame.pack(fill='x', pady=10)
        
        self.alert_label = tk.Label(header_frame, text="!!! CRITICAL ALERT !!!", 
                                   font=('Consolas', 24, 'bold'), fg='#ff0000', bg='#000000')
        self.alert_label.pack(pady=5)
        
        # Konten utama
        content_frame = tk.Frame(main_frame, bg='#000000')
        content_frame.place(relx=0.5, rely=0.5, anchor='center')
        
        # Logo hacker dengan efek
        logo_frame = tk.Frame(content_frame, bg='#000000')
        logo_frame.pack(pady=10)
        
        # Buat logo skull
        skull_img = Image.new('RGB', (120, 120), color='#000000')
        d = ImageDraw.Draw(skull_img)
        
        # Skull basic shape
        d.ellipse([10, 20, 110, 100], outline='#ff0000', width=3)
        
        # Eyes
        d.ellipse([30, 40, 50, 60], fill='#ff0000')
        d.ellipse([70, 40, 90, 60], fill='#ff0000')
        
        # Nose
        d.polygon([(60, 65), (55, 75), (65, 75)], fill='#ff0000')
        
        # Mouth
        d.arc([40, 80, 80, 100], 0, 180, fill='#ff0000', width=3)
        
        skull_photo = ImageTk.PhotoImage(skull_img)
        skull_label = tk.Label(logo_frame, image=skull_photo, bg='#000000')
        skull_label.image = skull_photo
        skull_label.pack()
        
        # TEKS PALING NGERI - HACKED BY LORD-OF-PHANTOM
        self.hacker_label = tk.Label(content_frame, 
                                    text="HACKED BY LORD-OF-PHANTOM", 
                                    font=('Consolas', 22, 'bold'), 
                                    fg='#ff00ff', bg='#000000')
        self.hacker_label.pack(pady=8)
        
        # TEKS JEPANG DENGAN EFEK
        self.japan_label = tk.Label(content_frame, 
                                   text="AES-256 で完全にロックされました", 
                                   font=('Consolas', 18, 'bold'), 
                                   fg='#00ffff', bg='#000000')
        self.japan_label.pack(pady=5)
        
        # Victim info
        victim_frame = tk.Frame(content_frame, bg='#000000')
        victim_frame.pack(pady=10, fill='x')
        
        tk.Label(victim_frame, text=f"VICTIM: {self.victim_name}", 
                font=('Consolas', 14), fg='#ff6600', bg='#000000').pack(pady=2)
        tk.Label(victim_frame, text=f"FILES ENCRYPTED: {self.files_encrypted}", 
                font=('Consolas', 14), fg='#ff6600', bg='#000000').pack(pady=2)
        
        # Ransom note
        tk.Label(content_frame, text="YOUR SYSTEM HAS BEEN COMPROMISED", 
                font=('Consolas', 20, 'bold'), fg='#ff0000', bg='#000000').pack(pady=8)
        tk.Label(content_frame, text="ALL FILES ARE ENCRYPTED WITH MILITARY-GRADE AES-256", 
                font=('Consolas', 12), fg='#ff3333', bg='#000000').pack(pady=3)
        tk.Label(content_frame, text="ENTER CORRECT PIN TO DECRYPT OR LOSE EVERYTHING FOREVER", 
                font=('Consolas', 12), fg='#ff3333', bg='#000000').pack(pady=3)
        
        # Countdown timer
        self.countdown_var = tk.StringVar()
        self.countdown_var.set("TIME REMAINING: 01:00:00")
        countdown_label = tk.Label(content_frame, textvariable=self.countdown_var,
                                 font=('Consolas', 16, 'bold'), fg='#ffff00', bg='#000000')
        countdown_label.pack(pady=10)
        
        # PIN ENTRY DENGAN EFEK NGERI
        pin_frame = tk.Frame(content_frame, bg='#000000')
        pin_frame.pack(pady=20)
        
        tk.Label(pin_frame, text="DECRYPTION PIN:", 
                font=('Consolas', 14, 'bold'), fg='#00ff00', bg='#000000').pack(pady=5)
        
        self.pin_entry = tk.Entry(pin_frame, font=('Consolas', 28, 'bold'), 
                                bg='#000000', fg='#00ff00', 
                                justify='center', width=12,
                                show='•',  # Bulet kecil lebih ngeri dari bintang
                                insertbackground='#ff0000',
                                bd=3, relief='solid', highlightcolor='#ff0000')
        self.pin_entry.pack(pady=10, padx=10)
        self.pin_entry.focus_force()
        
        # Bind ENTER dengan multiple method
        self.pin_entry.bind('<Return>', lambda e: self.check_pin())
        self.pin_entry.bind('<KP_Enter>', lambda e: self.check_pin())
        self.root.bind('<Return>', lambda e: self.check_pin())
        self.root.bind('<KP_Enter>', lambda e: self.check_pin())
        
        # Status dengan efek teks
        self.status_var = tk.StringVar()
        self.status_var.set("AWAITING AUTHORIZATION...")
        status_label = tk.Label(content_frame, textvariable=self.status_var,
                              font=('Consolas', 12, 'bold'), fg='#ffcc00', bg='#000000')
        status_label.pack(pady=15)
        
        # Footer dengan copyright hacker
        footer_frame = tk.Frame(main_frame, bg='#000000')
        footer_frame.pack(side='bottom', fill='x', pady=10)
        
        self.footer_label = tk.Label(footer_frame, 
                                   text="© 2025 LORD-OF-PHANTOM | GLOBAL CYBER TERROR NETWORK", 
                                   font=('Consolas', 10), fg='#666666', bg='#000000')
        self.footer_label.pack()
        
        self.ip_label = tk.Label(footer_frame, 
                               text=f"IP TRACKED: {self.get_fake_ip()}", 
                               font=('Consolas', 9), fg='#ff3333', bg='#000000')
        self.ip_label.pack(pady=2)
        
    def get_fake_ip(self):
        return f"{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}"
    
    def update_time(self):
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        self.time_label.config(text=f"SYSTEM TIME: {current_time}")
        self.root.after(1000, self.update_time)
    
    def start_countdown(self):
        """Countdown timer yang menambah tekanan psikologis"""
        def countdown():
            while self.countdown_seconds > 0 and self.root.winfo_exists():
                mins, secs = divmod(self.countdown_seconds, 60)
                hours, mins = divmod(mins, 60)
                self.countdown_var.set(f"TIME REMAINING: {hours:02d}:{mins:02d}:{secs:02d}")
                
                if self.countdown_seconds <= 300:  # 5 menit terakhir
                    self.countdown_var.set(f"!!! WARNING: {hours:02d}:{mins:02d}:{secs:02d} REMAINING !!!")
                    self.countdown_label.config(fg='#ff0000')
                    self.shake_intensity = 30
                
                self.countdown_seconds -= 1
                time.sleep(1)
        
        threading.Thread(target=countdown, daemon=True).start()
    
    def start_glitch_effects(self):
        """Efek glitch pada teks untuk membuatnya lebih ngeri"""
        def glitch_text():
            hacker_texts = [
                "HACKED BY LORD-OF-PHANTOM",
                "SYSTEM COMPROMISED",
                "DATA ENCRYPTED",
                "NO ESCAPE",
                "YOUR FILES ARE MINE"
            ]
            japan_texts = [
                "AES-256 で完全にロックされました",
                "暗号化済み",
                "復号化キーが必要",
                "時間切れ"
            ]
            
            while self.root.winfo_exists():
                if random.random() < 0.3:  # 30% chance untuk glitch
                    original_hacker = self.hacker_label.cget("text")
                    original_japan = self.japan_label.cget("text")
                    
                    # Pilih teks glitch acak
                    glitch_hacker = random.choice(hacker_texts)
                    glitch_japan = random.choice(japan_texts)
                    
                    # Apply glitch effect
                    self.hacker_label.config(text=glitch_hacker, fg='#ff00ff')
                    self.japan_label.config(text=glitch_japan, fg='#00ffff')
                    
                    # Kembalikan setelah 100ms
                    time.sleep(0.1)
                    self.hacker_label.config(text=original_hacker, fg='#ff00ff')
                    self.japan_label.config(text=original_japan, fg='#00ffff')
                
                time.sleep(random.uniform(2, 5))
        
        threading.Thread(target=glitch_text, daemon=True).start()
        
        def blinking_alert():
            """Efek blinking pada alert"""
            while self.root.winfo_exists():
                self.alert_label.config(fg='#ff0000')
                time.sleep(0.5)
                self.alert_label.config(fg='#ffffff')
                time.sleep(0.5)
        
        threading.Thread(target=blinking_alert, daemon=True).start()
    
    def check_pin(self):
        """Verifikasi PIN dengan efek ngeri"""
        pin = self.pin_entry.get().strip()
        print(f"!!! PIN ATTEMPT: {pin} !!!")
        
        if pin == self.correct_pin:
            self.trigger_success_sequence()
        else:
            self.trigger_failure_sequence()
    
    def trigger_success_sequence(self):
        """Sequence saat PIN benar - dramatis tapi positif"""
        self.status_var.set("✓ PIN VERIFIED! INITIATING DECRYPTION...")
        self.pin_entry.config(fg='#00ff00', bg='#003300')
        self.root.update()
        
        # Green flash effect
        for _ in range(3):
            self.root.config(bg='#00ff00')
            self.bg_label.config(bg='#00ff00')
            self.root.update()
            time.sleep(0.1)
            self.root.config(bg='#000000')
            self.bg_label.config(bg='#000000')
            self.root.update()
            time.sleep(0.1)
        
        time.sleep(1)
        self.status_var.set("✓ SYSTEM UNLOCKED! FILES RESTORED!")
        self.root.update()
        time.sleep(2)
        self.unlock_system()
    
    def trigger_failure_sequence(self):
        """Sequence saat PIN salah - SANGAT NGERI"""
        self.status_var.set("✗ INVALID PIN! SECURITY BREACH DETECTED!")
        self.pin_entry.config(bg='#330000', fg='#ff0000')
        self.root.bell()
        
        # Red screen flash
        for _ in range(5):
            self.root.config(bg='#ff0000')
            self.bg_label.config(bg='#ff0000')
            self.alert_label.config(fg='#ffffff')
            self.root.update()
            time.sleep(0.05)
            self.root.config(bg='#000000')
            self.bg_label.config(bg='#000000')
            self.alert_label.config(fg='#ff0000')
            self.root.update()
            time.sleep(0.05)
        
        # Intense shake
        self.shake_window(intensity=40, duration=1.0)
        
        # Reset PIN field
        self.pin_entry.delete(0, tk.END)
        self.root.after(1000, lambda: self.pin_entry.config(bg='#000000', fg='#00ff00'))
        self.root.after(1500, lambda: self.status_var.set("AWAITING AUTHORIZATION..."))
        self.root.after(1500, lambda: self.pin_entry.focus_force())
    
    def shake_window(self, intensity=20, duration=0.5):
        """Efek guncang yang lebih intens"""
        original_x = self.root.winfo_x()
        original_y = self.root.winfo_y()
        end_time = time.time() + duration
        
        while time.time() < end_time:
            offset_x = random.randint(-intensity, intensity)
            offset_y = random.randint(-intensity, intensity)
            self.root.geometry(f"+{original_x + offset_x}+{original_y + offset_y}")
            self.root.update()
            time.sleep(0.01)
        
        self.root.geometry(f"+{original_x}+{original_y}")
    
    def trigger_nuclear_protocol(self):
        """Protokol darurat saat coba ditutup"""
        print("!!! NUCLEAR PROTOCOL ACTIVATED !!!")
        self.status_var.set("!!! EMERGENCY LOCKDOWN !!!")
        
        # Maximum intensity shake
        threading.Thread(target=lambda: self.shake_window(intensity=50, duration=3.0), daemon=True).start()
        
        # Red alert sequence
        for _ in range(10):
            self.root.config(bg='#ff0000')
            self.bg_label.config(bg='#ff0000')
            self.alert_label.config(text="!!! SYSTEM BREACH ATTEMPT DETECTED !!!", fg='#ffffff')
            self.root.update()
            time.sleep(0.1)
            self.root.config(bg='#000000')
            self.bg_label.config(bg='#000000')
            self.alert_label.config(text="!!! CRITICAL ALERT !!!", fg='#ff0000')
            self.root.update()
            time.sleep(0.1)
        
        self.status_var.set("LOCKDOWN COMPLETE. NO ESCAPE.")
        self.pin_entry.config(state='disabled')
    
    def activate_emergency_lockdown(self):
        """Lockdown darurat"""
        self.status_var.set("!!! EMERGENCY LOCKDOWN INITIATED !!!")
        self.shake_window(intensity=30, duration=1.0)
        self.countdown_seconds -= 300  # Kurangi 5 menit
        return "break"
    
    def unlock_system(self):
        """Unlock system dengan sequence aman"""
        print("!!! SYSTEM UNLOCKED !!!")
        try:
            self.root.destroy()
        except:
            pass
        sys.exit(0)
    
    def force_focus(self):
        """Paksa focus dengan intensitas tinggi"""
        try:
            if self.root.winfo_exists():
                self.root.attributes('-topmost', True)
                self.root.focus_force()
                self.root.lift()
                self.pin_entry.focus_force()
                
                # Jika window tidak aktif, trigger alert
                if not self.root.focus_get():
                    self.status_var.set("!!! FOCUS LOST! RECOVERING... !!!")
        except:
            pass
        finally:
            self.root.after(30, self.force_focus)  # Lebih cepat
    
    def prevent_minimize(self):
        """Cegah minimize dengan force restore"""
        try:
            if self.root.winfo_exists():
                if self.root.state() == 'iconic':
                    self.root.deiconify()
                    self.root.attributes('-fullscreen', True)
                    self.trigger_failure_sequence()
                if not self.root.attributes('-fullscreen'):
                    self.root.attributes('-fullscreen', True)
        except:
            pass
        finally:
            self.root.after(50, self.prevent_minimize)
    
    def start_protection(self):
        """Mulai semua proteksi dengan prioritas tinggi"""
        self.force_focus()
        self.prevent_minimize()
        
    def run(self):
        # Hide console di Windows dengan cara lebih agresif
        if os.name == 'nt':
            try:
                import ctypes
                ctypes.windll.kernel32.SetConsoleTitleW("Windows System Service")
                hwnd = ctypes.windll.kernel32.GetConsoleWindow()
                if hwnd:
                    ctypes.windll.user32.ShowWindow(hwnd, 0)
                    ctypes.windll.user32.SetWindowPos(hwnd, -1, 0, 0, 0, 0, 0x0001 | 0x0002 | 0x0004)
            except:
                pass
        
        print("!!! NIGHTMARE LOCK ACTIVATED !!!")
        self.root.mainloop()

if __name__ == "__main__":
    # Set process priority ke high
    if os.name == 'nt':
        try:
            import psutil
            p = psutil.Process(os.getpid())
            p.nice(psutil.HIGH_PRIORITY_CLASS)
        except:
            pass
    
    app = NightmareLock()
    app.run()