# ==================================================
# GENERATE data.html DARI HASIL ANALISIS PYTHON
# Jalankan:  python python/generate_html.py
# File ini memakai data dan hasil analisis dari main.py
# ==================================================

import os

from main import responden, stat, frek_platform, frek_kategori, platform_teratas

CSS = """
    * { box-sizing: border-box; }
    html, body { overscroll-behavior: none; }
    body { overflow-x: clip; }
    img { max-width: 100%; }
    body { font-family: Arial, sans-serif; margin: 0; background: #f0f9ff; color: #1e293b; line-height: 1.6; }
    header { background: #0e7490; color: white; padding: 20px; text-align: center; }
    header h1 { margin: 0 0 10px; }
    nav a { margin: 0 15px; color: white; font-weight: bold; text-decoration: none; }
    nav a:hover, nav a.aktif { text-decoration: underline; }
    main { max-width: 900px; margin: 30px auto; padding: 0 20px; }
    h2 { color: #0e7490; border-bottom: 2px solid #67e8f9; padding-bottom: 4px; }
    .kartu { background: white; border-radius: 8px; padding: 16px 20px; margin-bottom: 16px; box-shadow: 0 1px 4px rgba(0,0,0,0.08); }
    .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 12px; }
    .angka { font-size: 28px; font-weight: bold; color: #0e7490; }
    table { width: 100%; border-collapse: collapse; background: white; }
    th, td { border: 1px solid #cbd5e1; padding: 8px; text-align: left; }
    th { background: #0e7490; color: white; }
    tbody tr:nth-child(even) { background: #ecfeff; }
    .tabel-wadah { overflow-x: auto; }
    form label { display: block; margin-top: 12px; font-weight: bold; }
    input, select, textarea { width: 100%; padding: 8px; margin-top: 4px; border: 1px solid #94a3b8; border-radius: 4px; font-family: inherit; }
    .pilihan label { display: inline; font-weight: normal; margin-right: 12px; }
    .pilihan input { width: auto; }
    button { margin-top: 16px; background: #0e7490; color: white; border: none; padding: 10px 24px; border-radius: 4px; font-size: 16px; cursor: pointer; }
    button:hover { background: #155e75; }
    .sumber { font-size: 13px; color: #64748b; }
    footer { text-align: center; padding: 15px; background: #0f4c57; color: white; margin-top: 30px; }
    @media (max-width: 600px) {
      nav a { display: inline-block; margin: 4px 8px; }
      header h1 { font-size: 22px; }
    }
"""


def buat_baris(no, d):
    """Membuat satu baris tabel HTML untuk satu responden."""
    return (f"          <tr><td>{no}</td><td>{d['kode']}</td><td>{d['platform']}</td>"
            f"<td>{d['jam']}</td><td>{d['tujuan']}</td><td>{d['kategori']}</td></tr>\n")


def buat_baris_frekuensi(frekuensi, total):
    """Membuat baris tabel jumlah dan persentase dari dictionary frekuensi."""
    baris = ""
    for nama in sorted(frekuensi, key=frekuensi.get, reverse=True):
        jumlah = frekuensi[nama]
        baris += f"          <tr><td>{nama}</td><td>{jumlah}</td><td>{jumlah / total * 100:.0f}%</td></tr>\n"
    return baris


total = len(responden)
baris_responden = ""
for no, d in enumerate(responden, 1):
    baris_responden += buat_baris(no, d)

html = f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Data | Survei Media Sosial Mahasiswa</title>
  <style>{CSS}  </style>
</head>
<body>
  <header>
    <h1>Survei Media Sosial Mahasiswa</h1>
    <nav>
      <a href="index.html">Beranda</a>
      <a href="data.html" class="aktif">Data</a>
      <a href="kontak.html">Kontak</a>
    </nav>
  </header>
  <main>
    <h2>Ringkasan Hasil Analisis</h2>
    <div class="grid">
      <div class="kartu"><div class="angka">{total}</div>responden</div>
      <div class="kartu"><div class="angka">{stat['rata']:.2f} jam</div>rata-rata per hari</div>
      <div class="kartu"><div class="angka">{stat['min']} / {stat['max']} jam</div>terendah / tertinggi</div>
      <div class="kartu"><div class="angka">{platform_teratas}</div>platform terbanyak</div>
    </div>
    <p>Median penggunaan adalah {stat['median']} jam per hari. Kategori: Ringan (kurang dari 2 jam), Sedang (2 sampai 4 jam), Berat (lebih dari 4 jam).</p>

    <h2>Data Responden</h2>
    <div class="tabel-wadah">
      <table>
        <thead>
          <tr><th>No</th><th>Kode</th><th>Platform</th><th>Jam/Hari</th><th>Tujuan</th><th>Kategori</th></tr>
        </thead>
        <tbody>
{baris_responden}        </tbody>
      </table>
    </div>

    <h2>Platform Favorit</h2>
    <div class="tabel-wadah">
    <table>
      <thead><tr><th>Platform</th><th>Jumlah</th><th>Persentase</th></tr></thead>
      <tbody>
{buat_baris_frekuensi(frek_platform, total)}      </tbody>
    </table>
    </div>

    <h2>Kategori Pengguna</h2>
    <div class="tabel-wadah">
    <table>
      <thead><tr><th>Kategori</th><th>Jumlah</th><th>Persentase</th></tr></thead>
      <tbody>
{buat_baris_frekuensi(frek_kategori, total)}      </tbody>
    </table>
    </div>
    <p class="sumber">Data contoh buatan kelompok (bukan data pribadi asli). Tabel ini dibuat otomatis oleh program python/generate_html.py.</p>
  </main>
  <footer><p>&copy; 2026 Kelompok 14 — Komputer dan Masyarakat (TIF07) IAHN-TP Palangka Raya</p></footer>
</body>
</html>
"""

# Lokasi file dihitung dari folder skrip ini, jadi bisa dijalankan dari folder mana saja
folder_proyek = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
lokasi_output = os.path.join(folder_proyek, "html", "data.html")

with open(lokasi_output, "w", encoding="utf-8") as f:
    f.write(html)
print("\ndata.html berhasil dibuat di folder html/")
