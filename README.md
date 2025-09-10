Simple Web Server API dengan Docker
Proyek ini adalah server web sederhana yang dibuat dengan Python dan framework Flask. Tujuan utamanya adalah untuk menyajikan halaman web dengan berbagai ukuran file (10KB, 100KB, 1MB, 5MB, dan 10MB). Seluruh aplikasi ini dikemas ke dalam sebuah Docker container, sehingga dapat dijalankan di mana saja dengan mudah tanpa perlu instalasi tambahan.

Fitur Utama
API Sederhana: Menyediakan endpoint untuk menyajikan halaman web statis.

File Dinamis: Skrip Python akan secara otomatis membuat file HTML dengan ukuran yang telah ditentukan.

Containerized: Seluruh aplikasi berjalan di dalam Docker, memastikan portabilitas dan lingkungan yang konsisten.

Cara Menjalankan Aplikasi
Pastikan Anda sudah menginstal Docker di laptop Anda. Setelah itu, ikuti langkah-langkah di bawah ini.

1. Klon Repositori
Buka terminal atau Command Prompt dan klon repositori ini.

git clone [https://github.com/CandraRekaf/nama-repo-anda.git](https://github.com/CandraRekaf/nama-repo-anda.git)
cd nama-repo-anda

2. Bangun Image Docker
Gunakan Dockerfile untuk membangun image Docker. Perintah ini akan menginstal semua dependensi dan menjalankan skrip generate_files.py untuk membuat file HTML.

docker build -t simple-api-html .

3. Jalankan Container
Jalankan container dari image yang sudah Anda bangun. Port 8000 di dalam container akan dipetakan ke port 8000 di laptop Anda.

docker run -p 8000:8000 simple-api-html

Server akan mulai berjalan dan menunggu koneksi.

4. Akses Aplikasi di Browser
Buka browser web Anda dan kunjungi URL berikut untuk melihat halaman indeks:

http://localhost:8000

Dari sana, Anda dapat mengklik tautan untuk melihat halaman dengan berbagai ukuran file.

Struktur Proyek
app.py: Server web utama yang dibuat dengan Flask.

generate_files.py: Skrip untuk membuat file-file HTML.

requirements.txt: Daftar dependensi Python (Flask).

Dockerfile: Instruksi untuk membangun image Docker.

README.md: Dokumentasi proyek ini.