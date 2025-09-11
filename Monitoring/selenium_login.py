from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time
import os

# Buat folder screenshots jika belum ada
screenshots_dir = "screenshots"
if not os.path.exists(screenshots_dir):
    os.makedirs(screenshots_dir)
    print(f"📁 Folder '{screenshots_dir}' dibuat.")

# ✅ URL Login Asli — tanpa parameter panjang
LOGIN_REAL_URL = "https://coretaxdjp.pajak.go.id/identityproviderportal/Account/Login"
# 🧪 URL Simulasi — fallback
FALLBACK_URL = "https://httpbin.org/forms/post"

def open_coretax_login():
    print("🚀 Menyiapkan browser otomatis...")

    # Setup Chrome
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.set_window_size(1366, 768)  # Biar screenshot konsisten

    urls_to_try = [LOGIN_REAL_URL, FALLBACK_URL]

    try:
        for url in urls_to_try:
            try:
                print(f"🌐 Mencoba membuka: {url}")
                driver.get(url)
                time.sleep(5)  # Tunggu lebih lama untuk halaman pajak

                # Ambil judul halaman
                title = driver.title or "Tanpa Judul"
                print(f"🔖 Judul Halaman: {title}")

                # Bersihkan judul untuk nama file
                safe_title = "".join(x for x in title if x.isalnum() or x in "._- ")[:30]
                screenshot_filename = f"{safe_title}.png".replace(" ", "_")
                screenshot_path = os.path.join(screenshots_dir, screenshot_filename)

                # Ambil screenshot
                driver.save_screenshot(screenshot_path)
                print(f"📸 Screenshot disimpan di: {screenshot_path}")

                # Verifikasi UI — apakah ada elemen login?
                if "CORETAX" in title.upper():
                    print("✅ Verifikasi UI: Halaman login Coretax terdeteksi.")
                else:
                    print("ℹ️ Verifikasi UI: Halaman simulasi digunakan.")

                print(f"✅ Berhasil membuka halaman via: {url}")
                return

            except Exception as e:
                print(f"❌ Gagal membuka {url}: {e}")
                print("➡️ Mencoba URL berikutnya...")

        print("🔴 Semua URL gagal dibuka.")

    finally:
        print("🚪 Menutup browser...")
        driver.quit()


if __name__ == "__main__":
    print("════════════════════════════════════")
    print("   🤖 HYBRID UI VERIFICATION TESTER")
    print("════════════════════════════════════")
    print("Berdasarkan KT-12/2025: Sistem memiliki validasi ketat & anti-bot")
    print("════════════════════════════════════")
    open_coretax_login()
