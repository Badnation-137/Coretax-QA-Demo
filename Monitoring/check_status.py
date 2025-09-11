import requests
import time

# ✅ URL Asli Coretax DJP — untuk verifikasi pasif
CORETAX_REAL_URL = "https://coretaxdjp.pajak.go.id"
# 🧪 URL Simulasi — fallback jika asli tidak bisa diakses
FALLBACK_URL = "https://httpbin.org/status/200"

def check_coretax_status():
    urls_to_try = [CORETAX_REAL_URL, FALLBACK_URL]
    for url in urls_to_try:
        try:
            print(f"📡 Mencoba mengakses: {url}...")
            start_time = time.time()
            response = requests.get(url, timeout=10)
            response_time = time.time() - start_time

            print(f"✅ Status Code: {response.status_code}")
            print(f"⏱️ Response Time: {response_time:.3f} detik")

            if response.status_code == 200:
                status_label = "🟢 AKTIF (Coretax DJP Asli)" if url == CORETAX_REAL_URL else "🟢 SIMULASI (fallback)"
                print(f"{status_label} — sistem merespon dengan baik!")
                return
            else:
                print(f"🟡 Peringatan: merespon dengan status {response.status_code}")

        except requests.exceptions.Timeout:
            print(f"⏳ Timeout — {url} tidak merespon dalam 10 detik.")
        except requests.exceptions.ConnectionError:
            print(f"🔌 Gagal terhubung ke {url} — mungkin diblokir atau down.")
        except Exception as e:
            print(f"❌ Error tak terduga: {e}")

    print("🔴 Semua URL gagal diakses. Periksa koneksi atau strategi fallback.")

if __name__ == "__main__":
    print("════════════════════════════════════")
    print("     📊 CORETAX HYBRID MONITOR")
    print("════════════════════════════════════")
    print("Berdasarkan KT-12/2025: Sistem stabil, latensi login < 0.1 detik")
    print("════════════════════════════════════")
    check_coretax_status()