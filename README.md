# 🎮 Gesture Sensor Game – Subway Surfers Controller (MediaPipe + OpenCV + PyAutoGUI)

Proyek ini memungkinkan kamu untuk **mengontrol game Subway Surfers hanya dengan gerakan tangan**, tanpa keyboard!  
Dengan bantuan **MediaPipe** dan **OpenCV**, sistem mendeteksi jumlah jari yang terangkat lalu mengubahnya menjadi **tekanan tombol otomatis** (`up`, `down`, `left`, `right`) menggunakan **PyAutoGUI**.

---

## ⚙️ 1. Instalasi Python

1. Unduh dan instal **Python 3.10 atau 3.11** dari:  
   👉 [https://www.python.org/downloads/](https://www.python.org/downloads/)

2. Saat instalasi:
   - Centang **Add Python to PATH**
   - Klik **Install Now**

3. Cek instalasi:
   ```bash
   python --version
   ```
   Contoh output:
   ```
   Python 3.11.7
   ```

---

## 📁 2. Struktur Folder Project

Buka terminal / PowerShell dan buat folder:
```bash
mkdir GestureGame-SubwaySurf
cd GestureGame-SubwaySurf
```

Isi folder:
```
GestureGame-SubwaySurf/
│
├── finger_gesture.py        # File utama (deteksi tangan + kontrol keyboard)
├── requirements.txt         # Daftar library
├── README.md                # Dokumentasi proyek
└── (opsional) venv/         # Virtual environment
```

---

## 🧩 3. (Opsional) Virtual Environment

Disarankan agar library proyek tidak bercampur dengan sistem global.

```bash
python -m venv venv
```

Aktifkan:

- **Windows:**
  ```bash
  venv\Scripts\activate
  ```
- **Mac/Linux:**
  ```bash
  source venv/bin/activate
  ```

---

## 📦 4. Install Library

Isi file `requirements.txt` dengan:
```
opencv-python
mediapipe
pyautogui
```

Lalu install semuanya:
```bash
pip install -r requirements.txt
```

---

## ▶️ 5. Menjalankan Program

Pastikan kamu sudah berada di dalam folder project, lalu jalankan:
```bash
python finger_gesture.py
```

Sebelum menjalankan:
- Pastikan **webcam aktif dan dikenali**
- Pastikan **game Subway Surfers** (di browser atau emulator) sedang aktif dan jendelanya **terfokus**

> Tekan **ESC** untuk keluar dari program.

---

## 🖐️ 6. Gesture dan Aksi di Game

| Jumlah Jari | Gesture | Aksi di Game | Tombol Keyboard |
|--------------|----------|---------------|-----------------|
| ✊ 0 jari | Fist | Diam / Tidak bergerak | — |
| ☝️ 1 jari | One | Lompat | `↑` (Up) |
| ✌️ 2 jari | Two | Meluncur / Turun | `↓` (Down) |
| 🤟 3 jari | Three | Geser ke kanan | `→` (Right) |
| ✋ 4 jari | Four | Geser ke kiri | `←` (Left) |

> Gesture dikenali setelah beberapa frame stabil untuk mencegah deteksi palsu.  
> Semua aksi dikirim ke game menggunakan **PyAutoGUI**.

---

## 💡 7. Tips Agar Deteksi Stabil

✅ Gunakan **pencahayaan yang terang**  
✅ Gunakan **background polos** (tidak ramai warna)  
✅ Jaga **jarak tangan dari kamera sekitar 30–60 cm**  
✅ Hindari **gerakan cepat atau blur**  
✅ Pastikan hanya **satu tangan** yang terlihat kamera  

---

## 🧰 8. Troubleshooting

| Masalah | Penyebab | Solusi |
|----------|-----------|--------|
| `ModuleNotFoundError` | Library belum diinstal | Jalankan `pip install -r requirements.txt` |
| Kamera tidak muncul | Webcam sedang dipakai aplikasi lain | Tutup Zoom, OBS, atau aplikasi lain yang menggunakan kamera |
| Gesture tidak akurat | Pencahayaan kurang atau tangan miring | Tambah pencahayaan dan posisikan tangan tegak lurus |
| Tidak ada respon di game | Jendela game tidak fokus | Klik jendela Subway Surfers sebelum menjalankan gesture |

---

## 🧠 9. Tentang Program

**`finger_gesture.py`** melakukan:
- Deteksi tangan secara real-time menggunakan **MediaPipe**
- Menghitung jumlah jari terbuka untuk menentukan gesture
- Mengirim sinyal keyboard otomatis dengan **PyAutoGUI**
- Menampilkan hasil deteksi di layar menggunakan **OpenCV**

---

## 🏁 10. Penutup

Dengan proyek ini, kamu bisa memainkan **Subway Surfers hanya dengan gerakan tangan**, tanpa menyentuh keyboard!  
Eksperimenlah dengan posisi kamera, pencahayaan, dan jarak tangan untuk mendapatkan performa terbaik 🎮✨