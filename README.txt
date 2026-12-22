=====================================================================
README - PROYEK AKHIR KOMPUTER DAN MASYARAKAT (TIF07)
=====================================================================

Nama Proyek : Survei Media Sosial Mahasiswa
Nomor & Tema: Kelompok 14 — Tema No. 9 (Survei Media Sosial Mahasiswa)
Materi      : P9 (Media Sosial dan Psikologi Digital),
              P11 (Python Dasar 2: Analisis Data Sederhana)
Dosen       : I Wayan Sindia Griya Danika, S.Kom., M.T.
T.A.        : 2026/2027, Semester V (Ganjil)

Anggota     :
  1. Bramanda Putra Hungcy (2404014) — Kelas A — Ketua
  2. Dicky Saaputra (2404033) — Kelas B
  3. Gusti Owen E.P. (2404035) — Kelas B
  4. Alpedro Sellodisva (2404015) — Kelas A

Cara membuka website   : buka html/index.html di browser
Cara menjalankan Python: python python/main.py
Library tambahan       : tidak ada (hanya bawaan Python, modul os)
Bagian yang dibantu AI : Claude (Anthropic) membantu menyusun data
                         contoh, kode main.py dan generate_html.py,
                         serta kode HTML/CSS ketiga halaman. Seluruh
                         kode sudah dipelajari dan diuji oleh kelompok.

---------------------------------------------------------------------
1. DESKRIPSI PROYEK
---------------------------------------------------------------------
Proyek ini menganalisis kebiasaan bermedia sosial 20 responden
mahasiswa (data contoh): berapa jam per hari mereka memakai media
sosial, platform yang paling sering dipakai, dan tujuan pemakaiannya.
Hasil analisis Python ditampilkan di website pada halaman data.html.

---------------------------------------------------------------------
2. STRUKTUR FOLDER
---------------------------------------------------------------------
Kelompok14_Survei_Media_Sosial/
├── html/
│   ├── index.html        Beranda: tentang proyek, data medsos
│   │                     Indonesia, dampak, tips, anggota
│   ├── data.html         Hasil analisis (dibuat otomatis oleh Python)
│   └── kontak.html       Form isi survei media sosial
├── python/
│   ├── main.py           Program analisis data survei
│   └── generate_html.py  Program pembuat data.html otomatis
├── screenshot/
│   ├── website_index.png
│   ├── website_data.png
│   ├── website_kontak.png
│   └── python_run.png
└── README.txt

---------------------------------------------------------------------
3. FITUR PROGRAM PYTHON (main.py)
---------------------------------------------------------------------
- Data 20 responden disimpan sebagai list berisi dictionary
  (kode, platform, jam per hari, tujuan).
- Fungsi buatan sendiri (dengan docstring):
    tentukan_kategori()  -> Ringan (<2 jam), Sedang (2-4 jam),
                            Berat (>4 jam)
    hitung_statistik()   -> min, max, rata-rata, median
    hitung_frekuensi()   -> jumlah per platform / tujuan / kategori
    cetak_bar()          -> grafik batang teks dengan karakter █
- Output: tabel teks rapi (f-string), ringkasan statistik, platform
  terbanyak, grafik batang teks, dan kesimpulan otomatis (if-elif-else).

---------------------------------------------------------------------
4. INTEGRASI HTML DAN PYTHON (Pendekatan 2)
---------------------------------------------------------------------
generate_html.py mengambil data dan hasil analisis dari main.py,
lalu menulis file html/data.html memakai open() dan write().

Jika data responden diubah:
  1. Edit daftar "responden" di python/main.py
  2. Jalankan: python python/generate_html.py
  3. Buka ulang html/data.html, tabel otomatis ikut berubah

---------------------------------------------------------------------
5. HALAMAN WEBSITE
---------------------------------------------------------------------
- Semua halaman memakai HTML5 (header, nav, main, footer) dan CSS
  di dalam <style>.
- CSS responsif: tampilan menyesuaikan layar HP (media query) dan
  tabel bisa digeser di dalam kotaknya sendiri.
- kontak.html memakai input text, email, select, number, radio,
  textarea, dan tombol submit. Form belum menyimpan jawaban karena
  website tidak memakai server (sesuai panduan). Setelah tombol Kirim
  Survei diklik dan kolom wajib terisi, JavaScript singkat menampilkan
  pop-up "Terima kasih" lalu mengosongkan form.

---------------------------------------------------------------------
6. SUMBER DATA
---------------------------------------------------------------------
- Data responden: data contoh buatan kelompok, bukan data pribadi
  asli. Responden hanya diberi kode R01 sampai R20.
- Angka media sosial Indonesia di index.html: Modul Pertemuan 9
  TIF07, yang mengutip We Are Social (2024-2025) dan IPSOS (2024).

---------------------------------------------------------------------
7. VERSI PYTHON
---------------------------------------------------------------------
Diuji dengan Python 3.13. Kode tidak memakai fitur khusus versi baru
(kunci dictionary di f-string memakai kutip tunggal), jadi aman di
Python 3.8 ke atas.
