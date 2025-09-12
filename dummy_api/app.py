from flask import Flask, request, jsonify
import time
import random
import string

app = Flask(__name__)

# 🎯 Benchmark dari KT-12/2025 (hanya untuk referensi & dokumentasi)
BENCHMARK_LOGIN = 0.1  # detik
BENCHMARK_SPT = 0.00118  # detik (1.18 milidetik)
BENCHMARK_FAKTUR = 0.1  # detik

@app.route('/login', methods=['POST'])
def login():
    start_time = time.time()
    
    data = request.get_json()
    npwp = data.get('npwp')
    password = data.get('password')

    if not npwp or not password:
        end_time = time.time()
        actual_latency = end_time - start_time
        return jsonify({
            "status": "error",
            "message": "NPWP dan password wajib diisi",
            "latency_sec": round(actual_latency, 6),
            "benchmark_djp_sec": BENCHMARK_LOGIN
        }), 400

    # Simulasi proses validasi login (tanpa delay buatan)
    # Di dunia nyata, ini termasuk query DB, validasi session, dll
    user_data = {
        "npwp": npwp,
        "name": "WAJIB PAJAK SIMULASI",
        "session_id": ''.join(random.choices(string.ascii_uppercase + string.digits, k=16))
    }

    end_time = time.time()
    actual_latency = end_time - start_time

    performance = "✅ Memenuhi benchmark DJP" if actual_latency <= BENCHMARK_LOGIN else "⚠️ Melebihi benchmark DJP"

    return jsonify({
        "status": "success",
        "message": "Login berhasil",
        "user": user_data,
        "latency_sec": round(actual_latency, 6),
        "benchmark_djp_sec": BENCHMARK_LOGIN,
        "performance": performance
    })

@app.route('/submit-spt', methods=['POST'])
def submit_spt():
    start_time = time.time()
    
    data = request.get_json()
    npwp = data.get('npwp')
    masa_pajak = data.get('masa_pajak')
    nilai_pajak = data.get('nilai_pajak')

    if not all([npwp, masa_pajak, nilai_pajak]):
        end_time = time.time()
        actual_latency = end_time - start_time
        return jsonify({
            "status": "error",
            "message": "Data SPT tidak lengkap",
            "latency_sec": round(actual_latency, 6),
            "benchmark_djp_sec": BENCHMARK_SPT
        }), 400

    # Simulasi proses simpan SPT ke database (tanpa delay buatan)
    spt_id = f"SPT-{random.randint(1000000, 9999999)}"

    end_time = time.time()
    actual_latency = end_time - start_time

    performance = "✅ Memenuhi benchmark DJP" if actual_latency <= BENCHMARK_SPT else "⚠️ Melebihi benchmark DJP"

    return jsonify({
        "status": "success",
        "message": "SPT berhasil disubmit",
        "spt_id": spt_id,
        "masa_pajak": masa_pajak,
        "nilai_pajak": nilai_pajak,
        "latency_sec": round(actual_latency, 6),
        "benchmark_djp_sec": BENCHMARK_SPT,
        "performance": performance
    })

@app.route('/generate-faktur', methods=['GET'])
def generate_faktur():
    start_time = time.time()
    
    npwp = request.args.get('npwp')
    
    if not npwp:
        end_time = time.time()
        actual_latency = end_time - start_time
        return jsonify({
            "status": "error",
            "message": "NPWP wajib disertakan",
            "latency_sec": round(actual_latency, 6),
            "benchmark_djp_sec": BENCHMARK_FAKTUR
        }), 400

    # Simulasi proses generate nomor faktur (tanpa delay buatan)
    faktur_number = f"{npwp}-{time.strftime('%Y%m-%d-%H%M%S')}-{random.randint(100,999)}"

    end_time = time.time()
    actual_latency = end_time - start_time

    performance = "✅ Memenuhi benchmark DJP" if actual_latency <= BENCHMARK_FAKTUR else "⚠️ Melebihi benchmark DJP"

    return jsonify({
        "status": "success",
        "message": "Faktur berhasil digenerate",
        "faktur_number": faktur_number,
        "latency_sec": round(actual_latency, 6),
        "benchmark_djp_sec": BENCHMARK_FAKTUR,
        "performance": performance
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