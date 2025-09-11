## 📅 Hari 4 — Functional Testing & Test Plan

✅ Postman Collection dibuat: `Coretax QA Demo - Functional Test`  
✅ Test Plan Excel selesai: 6 skenario uji (3 sukses, 3 error handling)  
✅ Semua skenario PASS → sistem simulasi berfungsi sesuai desain  
✅ 2 “bug” dilaporkan (typo pesan error, format faktur) → untuk simulasi perbaikan di iterasi berikutnya

### 🐞 Temuan QA (Simulasi Bug Report)

1. **Bug ID**: SIM-001  
   **Modul**: Login  
   **Deskripsi**: Pesan error menggunakan “password” — seharusnya “kata sandi” sesuai UI Coretax DJP asli.  
   **Severity**: Low | **Priority**: Low

2. **Bug ID**: SIM-002  
   **Modul**: Faktur  
   **Deskripsi**: Format nomor faktur tidak sesuai standar DJP — hanya simulasi sederhana.  
   **Severity**: Medium | **Priority**: Medium

➡️ **Kesimpulan**:  
Sistem simulasi berfungsi dengan baik — semua endpoint menangani input valid & invalid sesuai ekspektasi.  
“Bug” yang dilaporkan bersifat simulasi — untuk menunjukkan kedalaman analisis QA.

### 💡 Rekomendasi
- Gunakan Postman Collection ini untuk regression testing.
- Gunakan Test Plan ini sebagai dasar uji manual & otomatis.
- “Perbaiki bug” di iterasi berikutnya — jika ada waktu.