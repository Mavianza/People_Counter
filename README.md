# People Counter & Validation System

Sistem penghitung orang otomatis berbasis Computer Vision yang menggunakan **YOLOv8** dan **OpenCV** untuk menghitung, menganalisis stabilitas deteksi, dan memvalidasi jumlah orang terhadap data pembanding (simulasi RFID).

## 📋 Deskripsi

Program ini dirancang untuk:
1.  **Menghitung Orang**: Menggunakan model YOLOv8n untuk mendeteksi orang secara *real-time* melalui webcam.
2.  **Analisis Statistik**: Mengumpulkan data sampel selama durasi tertentu dan menghitung modus (nilai yang paling sering muncul) serta standar deviasi untuk memastikan data stabil.
3.  **Validasi Anomali**: Membandingkan hasil hitungan kamera dengan nilai referensi (hardcoded sebagai `RFID_COUNT`) untuk mendeteksi potensi kecurangan atau kesalahan sistem.

## 📂 Struktur Folder

* `src/camera_counter.py`: Kode sumber utama aplikasi.
* `requirements.txt`: Daftar pustaka Python yang diperlukan.
* `.gitignore`: Daftar file yang diabaikan oleh Git.

## ⚙️ Prasyarat

* **Python 3.8+**
* **Webcam** (Default index `0`)
* **Koneksi Internet** (Dibutuhkan saat pertama kali jalan untuk mengunduh model `yolov8n.pt`).

## 🚀 Instalasi

1.  **Clone Repository** (atau pastikan file sudah diunduh).
2.  **Buat Virtual Environment** (Disarankan):
    ```bash
    python -m venv venv
    
    # Windows:
    venv\Scripts\activate
    
    # Mac/Linux:
    source venv/bin/activate
    ```
3.  **Install Dependensi**:
    ```bash
    pip install -r requirements.txt
    ```
    *Modul `ultralytics` akan otomatis menginstall `opencv-python` dan `numpy` jika belum ada.*

## 🛠️ Konfigurasi

Pengaturan terdapat di bagian atas file `src/camera_counter.py`. Silakan ubah variabel berikut sesuai kebutuhan sebelum menjalankan program:

| Variabel | Default | Deskripsi |
| :--- | :--- | :--- |
| `SAMPLING_DURATION` | `20` | Durasi pengambilan sampel (detik). |
| `STD_THRESHOLD` | `3` | Batas toleransi standar deviasi. Jika `std_dev` > nilai ini, status menjadi INVALID. |
| `RFID_COUNT` | `2` | **PENTING**: Nilai pembanding statis (simulasi data tiket/RFID). Ubah ini sesuai jumlah orang yang diharapkan. |
| `CONFIDENCE` | `0.4` | Batas minimal keyakinan deteksi AI (0.0 - 1.0). |

## ▶️ Cara Menggunakan

1.  Jalankan program melalui terminal:
    ```bash
    python src/camera_counter.py
    ```
2.  Jendela kamera akan terbuka. Program akan menghitung orang selama `SAMPLING_DURATION`.
3.  **Kontrol Keyboard**:
    * Tekan `q` atau `Esc` untuk keluar paksa.
4.  Setelah waktu habis, jendela tertutup dan hasil analisis muncul di terminal.

## 📊 Logika Status Output

Program akan mencetak status akhir berdasarkan analisis berikut:

* **STATUS: INVALID (too few frames)**
    * *Penyebab*: Program berhenti sebelum data terkumpul minimal 5 frame.
* **STATUS: INVALID (unstable detection)**
    * *Penyebab*: Deteksi kamera tidak stabil (Standar Deviasi > `STD_THRESHOLD`). Orang mungkin bergerak terlalu cepat atau pencahayaan buruk.
* **STATUS: ANOMALY (possible cheating)**
    * *Penyebab*: Selisih antara hitungan kamera (Modus) dan `RFID_COUNT` adalah **3 atau lebih**.
* **STATUS: VALID**
    * *Penyebab*: Data stabil dan selisih hitungan masih dalam batas toleransi (< 3).

## 📝 Catatan Pengembang
Saat ini nilai `RFID_COUNT` masih bersifat *hardcoded* di dalam kode sumber. Untuk penggunaan produksi, disarankan memodifikasi kode agar menerima input dinamis (misalnya via argumen CLI atau API).
