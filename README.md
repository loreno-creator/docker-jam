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
 
## 3. Penjelasan Dockerfile
[
 
## 4. Cara Menjalankan
docker build -t jam-app .
docker run -d --name jam-container -p 5000:5000 jam-app
Buka http://localhost:5000
 
## 5. Hasil Implementasi
![Build](screenshots/03-docker-build.png)
![Images](screenshots/04-docker-images.png)
![Container](screenshots/05-docker-run-ps.png)
![Browser](screenshots/06-browser.png)
![API](screenshots/07-api.png)
 
## 6. Pembahasan
[isi: beda image dan container, alasan requirements.txt disalin lebih dulu,
 fungsi -p dan -d, keuntungan Docker, kendala yang Anda alami dan solusinya]
 
## 7. Kesimpulan
[isi: 2-3 kalimat]
 
## 8. Referensi
- Docker Documentation: https://docs.docker.com
- Flask Documentation: https://flask.palletsprojects.com
