# --- ІМПОРТ МОДУЛІВ ---
import time
import tkinter as tk
from tkinter import messagebox, scrolledtext
from tkinter import ttk
import threading
import subprocess
import os
import socket
import signal
import sys
from playwright.sync_api import sync_playwright

# Імпорт конфігурації
from config import (
    get_chrome_path, 
    CHROME_PROFILE_PATH, 
    URLS,
    DEBUG_MODE,
    WINDOW_ALWAYS_ON_TOP,
    IS_WINDOWS,
    IS_MAC
)

def auto_setup():
    """Перевірка та встановлення залежностей при першому запуску"""
    # 1. Створення папки профілю
    if not os.path.exists(CHROME_PROFILE_PATH):
        os.makedirs(CHROME_PROFILE_PATH, exist_ok=True)
        print("✅ Папку ChromeProfile створено.")

    # 2. Перевірка наявності Playwright
    try:
        import playwright
    except ImportError:
        print("📦 Встановлення бібліотек...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "playwright"])
        subprocess.check_call([sys.executable, "-m", "playwright", "install", "chromium"])
        print("✅ Бібліотеки встановлено.")

# Запускаємо установку перед ініціалізацією інтерфейсу
auto_setup()

# --- ГОЛОВНИЙ КЛАС ІНТЕРФЕЙСУ ---
class BlockerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("AutoNegativeTool")
        self.root.geometry("550x400")
        
        if WINDOW_ALWAYS_ON_TOP:
            self.root.attributes("-topmost", True)
        
        self.chrome_process = None

        # 1. Поле для введення Email
        tk.Label(root, text="Введіть Email для блокування:", font=("Roboto", 12, "bold")).pack(pady=10)
        self.email_entry = tk.Entry(root, font=("Roboto", 11), width=40)
        self.email_entry.pack(pady=5)
        self.email_entry.focus_set()

        # 2. Кнопка запуску
        self.start_btn = tk.Button(root, text="🚀 ЗАПУСТИТИ", command=self.start_threading, 
                                   bg="#28a745", fg="white", font=("Roboto", 12, "bold"), padx=20, pady=10)
        self.start_btn.pack(pady=10)

        # 3. БЛОК СТАТУСУ
        tk.Label(root, text="Поточний статус:", font=("Roboto", 11, "bold")).pack(pady=(10, 0))
        self.status_label = tk.Label(root, text="Очікування запуску...", font=("Roboto", 12), 
                                     fg="#28a745", bg="#333", width=60, height=2)
        self.status_label.pack(padx=10, pady=5)

        # 4. Прогрес-бар
        tk.Label(root, text="Прогрес виконання:", font=("Roboto", 11)).pack()
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(root, variable=self.progress_var, maximum=100, length=480, mode='determinate')
        self.progress_bar.pack(pady=5, padx=10)

        # 5. Текстове поле для логів
        self.log_area = scrolledtext.ScrolledText(root, width=65, height=12, font=("Roboto", 11), bg="#21262c", fg="white")
        self.log_area.pack(pady=10, padx=10)
        
        # Обробка натискання на "хрестик" вікна
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.bind('<Return>', lambda e: self.start_threading())

    def log(self, message):
        """Виводить повідомлення в консоль інтерфейсу."""
        self.log_area.insert(tk.END, f"[{time.strftime('%H:%M:%S')}] {message}\n")
        self.log_area.see(tk.END)
        self.root.update_idletasks()

    def set_status(self, text):
        """Оновлює статусний текст."""
        self.status_label.config(text=text)
        self.root.update_idletasks()

    def update_progress(self, value):
        """Оновлює прогрес-бар."""
        self.progress_var.set(value)
        self.root.update_idletasks()

    def is_chrome_running(self):
        """Перевіряє, чи вже відкритий Chrome на потрібному порту."""
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            return s.connect_ex(('localhost', 9222)) == 0

    def launch_chrome(self):
        """Запускає Chrome тільки якщо він ще не запущений."""
        if self.is_chrome_running():
            self.log("ℹ️ Chrome вже запущено на порту 9222. Використовую поточне вікно.")
            return

        chrome_path = get_chrome_path()
        
        if not chrome_path:
            self.log("❌ ПОМИЛКА: Chrome не знайдено! Встановіть Google Chrome.")
            return

        self.log("🌐 Запуск нового вікна Chrome...")
        
        # Параметри для запуску Chrome
        command = [
            chrome_path,
            "--remote-debugging-port=9222",
            f"--user-data-dir={CHROME_PROFILE_PATH}",
            "--no-first-run",
        ]
        
        # На Windows потрібні додаткові параметри
        if IS_WINDOWS:
            command.append("--disable-gpu")
            command.append("--no-sandbox")
        
        try:
            if DEBUG_MODE:
                # Режим відладки: бачити вихід Chrome
                self.chrome_process = subprocess.Popen(command)
            else:
                # Прихований режим: не бачити вихід Chrome
                if IS_WINDOWS:
                    self.chrome_process = subprocess.Popen(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=subprocess.CREATE_NO_WINDOW)
                else:
                    self.chrome_process = subprocess.Popen(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            
            time.sleep(5)  # Пауза для ініціалізації браузера
            self.log(f"✅ Chrome запущено (PID: {self.chrome_process.pid})")
        except Exception as e:
            self.log(f"⚠️ Помилка автозапуску: {e}")

    def on_closing(self):
        """Закриває Chrome та апку одночасно."""
        if self.chrome_process:
            self.log("🛑 Закриття Chrome...")
            try:
                if IS_WINDOWS:
                    self.chrome_process.terminate()
                else:
                    os.kill(self.chrome_process.pid, signal.SIGTERM)
            except:
                pass
        self.root.destroy()

    def start_threading(self):
        """Запуск процесу в окремому потоці."""
        email = self.email_entry.get().strip()
        if not email or "@" not in email:
            messagebox.showwarning("Помилка", "Введіть коректний Email")
            return
        
        self.start_btn.config(state=tk.DISABLED, text="⏳ У ПРОЦЕСІ...")
        self.log_area.delete(1.0, tk.END)
        self.update_progress(0)
        
        threading.Thread(target=self.run_logic, args=(email,), daemon=True).start()

    def run_logic(self, target_email):
        """Основна логіка автоматизації."""
        start_time = time.time()
        
        self.launch_chrome()
        
        with sync_playwright() as p:
            try:
                self.log("🔗 Підключення до Chrome...")
                self.set_status("Підключення до порту 9222")
                self.update_progress(10)
                
                browser = p.chromium.connect_over_cdp("http://localhost:9222")
                context = browser.contexts[0]
                
                # --- SOLIDGATE ПОШУК (Крок 0) ---
                self.log(f"🔍 Пошук для {target_email}")
                page1 = self.find_or_create_page(context, "hub.solidgate.com/payments/order")
                page1.goto(URLS["solidgate"])
                page1.get_by_test_id("customerEmail_textInput").fill(target_email)
                page1.get_by_test_id("order_search_filter_apply_btn").click()
                self.update_progress(20)
                
                try:
                    page1.locator("[data-testid*='order_search_table_row_0']").wait_for(state="visible", timeout=4000)
                except:
                    self.log("ℹ️ Замовлень не знайдено.")

                # --- ЗБІР CARD ID (Крок 1) ---
                unique_card_ids = []
                for x in range(101):
                    cell_id = f"order_search_table_row_{x}_cell_card_id"
                    btn_id = f"order_search_table_row_{x}_cell_card_id-tooltip_btn"
                    cell_locator = page1.get_by_test_id(cell_id)
                    if cell_locator.count() == 0: break
                    
                    try:
                        cell_locator.hover()
                        copy_btn = page1.get_by_test_id(btn_id)
                        copy_btn.wait_for(state="visible", timeout=1000)
                        copy_btn.click()
                        card_val = cell_locator.inner_text().strip()
                        if card_val and card_val not in unique_card_ids:
                            unique_card_ids.append(card_val)
                            self.log(f"   [+] Card ID: {card_val}")
                    except: continue
                self.update_progress(45)

                # --- БЛОКУВАННЯ (Кроки 2-11) ---
                if unique_card_ids:
                    self.log("🚫 Блокування в Solidgate...")
                    page2 = self.find_or_create_page(context, "fraud-prevention/pass-reject-list")
                    page2.goto(URLS["solidgate_blacklist"])
                    self.perform_blocking(page2, unique_card_ids, target_email)
                    self.update_progress(60)
                    
                    # Перемикання на UUnimo
                    self.log("🔄 Крок 10: Перемикання на UUnimo")
                    page2.get_by_test_id("account_switcher_btn").click()
                    page2.locator("a").filter(has_text="UUnimo").click()
                    time.sleep(2)
                    self.perform_blocking(page2, unique_card_ids, target_email)
                    self.update_progress(80)

                    # Крок 12: Перемикання на TTENTENS
                    self.log("🔄 Крок 12: Перемикання на TTENTENS")
                    page2.get_by_test_id("account_switcher_btn").click()
                    page2.locator("a").filter(has_text="TTENTENS").click()
                    time.sleep(1)
                
                # --- PAYCORE FIREWALL (Кроки 13-17) ---
                self.log("🔥 Крок 13: Paycore Firewall")
                page3 = self.find_or_create_page(context, "firewall/lists/ls_YdGY79p5FndQKSl8")
                page3.goto(URLS["paycore_firewall"])
                page3.get_by_role("button", name=" Add items").click()
                page3.get_by_role("button", name=" Single item").click()
                
                email_input = page3.get_by_role("textbox", name="dmytro.korenko@ops-team.tech")
                email_input.wait_for(state="visible")
                email_input.fill(target_email)
                page3.get_by_role("button", name="Submit").click()
                
                self.update_progress(100)
                self.set_status("ЗАВЕРШЕНО УСПІШНО!")
                self.log(f"🎉 ГОТОВО! Час: {round(time.time() - start_time, 2)} сек.")

            except Exception as e:
                self.log(f"❌ ПОМИЛКА: {str(e)}")
            finally:
                self.start_btn.config(state=tk.NORMAL, text="🚀 ЗАПУСТИТИ")

    def perform_blocking(self, page, cards, email):
        """Метод для блокування за кроками 3-9."""
        for card_id in cards:
            page.get_by_test_id("add_rule_btn_btn").click()
            page.get_by_text("RejectBlock a suspicious").click()
            page.locator("label").filter(has_text="Card ID").click()
            page.get_by_test_id("add_new_rule_modal_add_rule_modal_value_textInput").fill(card_id)
            page.get_by_test_id("add_new_rule_modal_add_rule_modal_submit_btn").click()
            time.sleep(0.3)
        
        page.get_by_test_id("add_rule_btn_btn").click()
        page.get_by_text("RejectBlock a suspicious").click()
        page.get_by_text("Customer email").click()
        page.get_by_test_id("add_new_rule_modal_add_rule_modal_value_textInput").fill(email)
        page.get_by_test_id("add_new_rule_modal_add_rule_modal_submit_btn").click()

    def find_or_create_page(self, context, url_substring):
        """Шукає вкладку за підрядком URL."""
        for page in context.pages:
            if url_substring in page.url: return page
        return context.new_page()

if __name__ == "__main__":
    root = tk.Tk()
    app = BlockerApp(root)
    root.mainloop()
