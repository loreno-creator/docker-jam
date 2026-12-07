from datetime import datetime
from zoneinfo import ZoneInfo
 
from flask import Flask, jsonify, request, render_template_string
 
app = Flask(__name__)

ZONES = {
    "WIB (Jakarta)": "Asia/Jakarta",
    "WITA (Makassar / Samarinda)": "Asia/Makassar",
    "WIT (Jayapura)": "Asia/Jayapura",
    "UTC": "UTC",
    "Tokyo": "Asia/Tokyo",
    "London": "Europe/London",
    "New York": "America/New_York",
}
 
HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli",
         "Agustus", "September", "Oktober", "November", "Desember"]
 
PAGE = """<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Aplikasi Jam Docker</title>
<style>
  body { margin:0; min-height:100vh; display:flex; align-items:center; justify-content:center;
         background:#0f172a; color:#e2e8f0; font-family:system-ui, sans-serif; }
  .card { text-align:center; background:#1e293b; padding:2.5rem 3rem; border-radius:16px; }
  #time { font-size:4.5rem; font-weight:700; letter-spacing:.05em; font-variant-numeric:tabular-nums; }
  #date { margin:.5rem 0 1.5rem; color:#94a3b8; font-size:1.2rem; }
  select { padding:.5rem 1rem; font-size:1rem; border-radius:8px; }
  small { display:block; margin-top:1.5rem; color:#64748b; }
</style>
</head>
<body>
  <div class="card">
    <div id="time">--:--:--</div>
    <div id="date">memuat...</div>
    <select id="tz">
      {% for name, tz in zones.items() %}
      <option value="{{ tz }}" {{ 'selected' if tz == 'Asia/Makassar' else '' }}>{{ name }}</option>
      {% endfor %}
    </select>
    <small>Dijalankan di dalam Docker container &middot; API: <code>/api/time</code></small>
  </div>
<script>
  async function tick() {
    const tz = document.getElementById('tz').value;
    try {
      const r = await fetch('/api/time?tz=' + encodeURIComponent(tz));
      const d = await r.json();
      document.getElementById('time').textContent = d.time;
      document.getElementById('date').textContent = d.date;
    } catch (e) { document.getElementById('date').textContent = 'Gagal mengambil waktu'; }
  }
  tick(); setInterval(tick, 1000);
  document.getElementById('tz').addEventListener('change', tick);
</script>
</body>
</html>"""
 
 
@app.route("/")
def index():
    return render_template_string(PAGE, zones=ZONES)
 
 
@app.route("/api/time")
def api_time():
    tz = request.args.get("tz", "Asia/Makassar")
    if tz not in ZONES.values():
        return jsonify(error="Zona waktu tidak didukung", tersedia=list(ZONES.values())), 400
    now = datetime.now(ZoneInfo(tz))
    return jsonify(
        timezone=tz,
        time=now.strftime("%H:%M:%S"),
        date=f"{HARI[now.weekday()]}, {now.day} {BULAN[now.month - 1]} {now.year}",
        iso=now.isoformat(),
    )
 
 
@app.route("/health")
def health():
    return jsonify(status="ok")
 
 
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
