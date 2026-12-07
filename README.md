# Aplikasi Jam Sederhana dengan Docker
 
Nama / NIM :Loreno Stevano Jelivan/2455208024
Kelas       :5 RPL
Mata Kuliah : Komputasi Paralel dan Terdistribusi
 
## 1. Deskripsi Aplikasi
Aplikasi ini adalah web jam digital sederhana yang dibuat dengan Python Flask dan dijalankan di dalam Docker container. Halaman utama menampilkan jam dan tanggal yang diperbarui setiap detik, dan pengguna bisa memilih zona waktu lewat dropdown (WIB, WITA, WIT, UTC, Tokyo, London, dan New York). Zona waktu bawaan adalah WITA.
 
## 2. Struktur Proyek
- app.py : kode aplikasi Flask
- requirements.txt : daftar dependensi
- Dockerfile : instruksi pembuatan image
- .dockerignore : file yang tidak ikut ke image
  
## 4. Cara Menjalankan
docker build -t jam-app .
docker run -d --name jam-container -p 5000:5000 jam-app
Buka http://localhost:5000
 
## 5. Hasil Implementasi
Docker terpasang dan berfungsi

Docker version

Build image berhasil

Docker build

Image jam-app terbentuk

Docker images

Container berjalan (status Up)

Docker run dan ps

Aplikasi jam tampil di browser (localhost:5000)

Tampilan browser

Respons API /api/time
## 6. Pembahasan
Image dan container. Image adalah template yang bersifat read-only, berisi sistem dasar, Python, dependensi, dan kode aplikasi. Container adalah image yang sedang dijalankan. Dari satu image jam-app saya bisa menjalankan beberapa container sekaligus, misalnya dengan port yang berbeda.

Cache layer. Setiap instruksi di Dockerfile menghasilkan satu layer. Karena requirements.txt disalin dan di-install sebelum app.py, perubahan pada kode tidak membuat Docker mengulang pip install. Hasilnya build berikutnya jauh lebih cepat.

Port mapping dan mode detached. Container berjalan di jaringan terisolasi, jadi port di dalamnya tidak otomatis bisa dibuka dari browser. Opsi -p 5000:5000 menghubungkan port 5000 komputer ke port 5000 container. Opsi -d membuat container berjalan di latar belakang sehingga terminal tetap bisa dipakai.

Keuntungan memakai Docker. Aplikasi berjalan dengan lingkungan yang sama di mana pun. Saya tidak perlu memasang Python dan Flask langsung di laptop, dan versi dependensi terjamin sama karena sudah tercatat di image. Aplikasi juga mudah dijalankan ulang atau dihapus tanpa mengotori sistem.

Kendala yang saya alami. Saat memasang Docker Desktop, instalasi gagal dengan pesan bahwa fitur Windows Virtual Machine Platform belum aktif. Instalasi per-user tidak punya hak administrator untuk mengaktifkannya. Saya mengatasinya dengan menjalankan wsl --install di PowerShell (Administrator), me-restart laptop, lalu menjalankan ulang installer Docker dengan backend WSL 2. Setelah itu proses build dan run berjalan lancar.
 
## 7. Kesimpulan
Aplikasi jam berbasis Flask berhasil dikemas ke dalam Docker image dan dijalankan sebagai container, lalu dapat diakses lewat localhost:5000. Dockerfile yang ditulis menyusun image dengan urutan yang memanfaatkan cache layer, dan port mapping membuat aplikasi di dalam container bisa diakses dari browser. Dari proyek ini saya memahami alur dasar Docker, yaitu menulis Dockerfile, membangun image, menjalankan container, lalu mengujinya.
 
## 8. Referensi
- Docker Documentation: https://docs.docker.com
- Flask Documentation: https://flask.palletsprojects.com
