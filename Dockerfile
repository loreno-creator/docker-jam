# Image dasar Python versi ringan
FROM python:3.12-slim
 
# Folder kerja di dalam container
WORKDIR /app
 
# Install dependensi lebih dulu (memanfaatkan cache layer Docker)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
 
# Salin kode aplikasi
COPY app.py .
 
# Port yang dipakai aplikasi
EXPOSE 5000
 
# Perintah menjalankan aplikasi
CMD ["python", "app.py"]
