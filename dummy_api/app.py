from flask import Flask, request, jsonify
import time
import random
import string

app = Flask(__name__)

# 🎯 Benchmark dari KT-12/2025
BENCHMARK_LOGIN = 0.1  # detik
BENCHMARK_SPT = 0.00118  # detik (1.18 milidetik)
BENCHMARK_FAKTUR = 0.1  # detik

def simulate_latency(target_latency):
    """Simulasikan latensi sesuai benchmark DJP"""
    # Tambahkan variasi kecil agar realistis
    simulated_latency = target_latency * random.uniform(0.8, 1.2)
    time.sleep(simulated_latency)
    return simulated_latency

@app.route('/login', methods=['POST'])
def login():
    start_time = time.time()
    
    # Simulasikan proses login
    data = request.get_json()
    npwp = data.get('npwp')
    password = data.get('password')

    # Validasi minimal
    if not npwp or not password:
        latency = simulate_latency(BENCHMARK_LOGIN * 0.5)  # Lebih cepat untuk error
        return jsonify({
            "status": "error",
            "message": "NPWP dan password wajib diisi",
            "latency_sec": round(latency, 6),
            "benchmark_djp_sec": BENCHMARK_LOGIN
        }), 400

    # Simulasikan validasi sukses
    simulated_latency = simulate_latency(BENCHMARK_LOGIN)
    
    return jsonify({
        "status": "success",
        "message": "Login berhasil",
        "user": {
            "npwp": npwp,
            "name": "WAJIB PAJAK SIMULASI",
            "session_id": ''.join(random.choices(string.ascii_uppercase + string.digits, k=16))
        },
        "latency_sec": round(simulated_latency, 6),
        "benchmark_djp_sec": BENCHMARK_LOGIN,
        "performance": "✅ Memenuhi benchmark DJP" if simulated_latency <= BENCHMARK_LOGIN else "⚠️ Melebihi benchmark DJP"
    })

@app.route('/submit-spt', methods=['POST'])
def submit_spt():
    start_time = time.time()
    
    data = request.get_json()
    npwp = data.get('npwp')
    masa_pajak = data.get('masa_pajak')
    nilai_pajak = data.get('nilai_pajak')

    if not all([npwp, masa_pajak, nilai_pajak]):
        latency = simulate_latency(BENCHMARK_SPT * 0.1)  # Sangat cepat untuk error
        return jsonify({
            "status": "error",
            "message": "Data SPT tidak lengkap",
            "latency_sec": round(latency, 6),
            "benchmark_djp_sec": BENCHMARK_SPT
        }), 400

    # Simulasikan proses submit SPT
    simulated_latency = simulate_latency(BENCHMARK_SPT)
    
    return jsonify({
        "status": "success",
        "message": "SPT berhasil disubmit",
        "spt_id": f"SPT-{random.randint(1000000, 9999999)}",
        "masa_pajak": masa_pajak,
        "nilai_pajak": nilai_pajak,
        "latency_sec": round(simulated_latency, 6),
        "benchmark_djp_sec": BENCHMARK_SPT,
        "performance": "✅ Memenuhi benchmark DJP" if simulated_latency <= BENCHMARK_SPT else "⚠️ Melebihi benchmark DJP"
    })

@app.route('/generate-faktur', methods=['GET'])
def generate_faktur():
    start_time = time.time()
    
    # Simulasikan generate nomor faktur
    npwp = request.args.get('npwp')
    
    if not npwp:
        latency = simulate_latency(BENCHMARK_FAKTUR * 0.5)
        return jsonify({
            "status": "error",
            "message": "NPWP wajib disertakan",
            "latency_sec": round(latency, 6),
            "benchmark_djp_sec": BENCHMARK_FAKTUR
        }), 400

    simulated_latency = simulate_latency(BENCHMARK_FAKTUR)
    
    # Format nomor faktur simulasi: NPWP-YYYYMM-DD-HHMMSS-XXX
    faktur_number = f"{npwp}-{time.strftime('%Y%m-%d-%H%M%S')}-{random.randint(100,999)}"
    
    return jsonify({
        "status": "success",
        "message": "Faktur berhasil digenerate",
        "faktur_number": faktur_number,
        "latency_sec": round(simulated_latency, 6),
        "benchmark_djp_sec": BENCHMARK_FAKTUR,
        "performance": "✅ Memenuhi benchmark DJP" if simulated_latency <= BENCHMARK_FAKTUR else "⚠️ Melebihi benchmark DJP"
    })

@app.route('/')
def home():
    return jsonify({
        "message": "Selamat datang di Dummy API Simulasi Coretax DJP",
        "endpoints": {
            "POST /login": "Simulasi login — benchmark: < 0.1 detik",
            "POST /submit-spt": "Simulasi submit SPT Masa — benchmark: ~1.18 milidetik",
            "GET /generate-faktur": "Simulasi generate nomor faktur — benchmark: < 0.1 detik"
        },
        "referensi": "Berdasarkan KT-12/2025 Perkembangan Informasi Terkini Coretax DJP"
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)