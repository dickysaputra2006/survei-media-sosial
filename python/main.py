# ==================================================
# ANALISIS SURVEI MEDIA SOSIAL MAHASISWA
# Proyek Akhir Komputer dan Masyarakat (TIF07)
# Data: data contoh buatan sendiri (bukan data pribadi asli)
# ==================================================

# ─── DATA RESPONDEN (list berisi dictionary) ───
responden = [
    {"kode": "R01", "platform": "TikTok",    "jam": 5.5, "tujuan": "Hiburan"},
    {"kode": "R02", "platform": "Instagram", "jam": 3.0, "tujuan": "Komunikasi"},
    {"kode": "R03", "platform": "YouTube",   "jam": 2.5, "tujuan": "Belajar"},
    {"kode": "R04", "platform": "TikTok",    "jam": 6.0, "tujuan": "Hiburan"},
    {"kode": "R05", "platform": "WhatsApp",  "jam": 1.5, "tujuan": "Komunikasi"},
    {"kode": "R06", "platform": "Instagram", "jam": 4.0, "tujuan": "Hiburan"},
    {"kode": "R07", "platform": "YouTube",   "jam": 3.5, "tujuan": "Belajar"},
    {"kode": "R08", "platform": "TikTok",    "jam": 4.5, "tujuan": "Belanja"},
    {"kode": "R09", "platform": "WhatsApp",  "jam": 2.0, "tujuan": "Komunikasi"},
    {"kode": "R10", "platform": "TikTok",    "jam": 7.0, "tujuan": "Hiburan"},
    {"kode": "R11", "platform": "Instagram", "jam": 2.5, "tujuan": "Berita"},
    {"kode": "R12", "platform": "YouTube",   "jam": 1.0, "tujuan": "Belajar"},
    {"kode": "R13", "platform": "TikTok",    "jam": 3.0, "tujuan": "Hiburan"},
    {"kode": "R14", "platform": "X",         "jam": 2.0, "tujuan": "Berita"},
    {"kode": "R15", "platform": "Instagram", "jam": 5.0, "tujuan": "Hiburan"},
    {"kode": "R16", "platform": "WhatsApp",  "jam": 1.5, "tujuan": "Komunikasi"},
    {"kode": "R17", "platform": "TikTok",    "jam": 4.0, "tujuan": "Belanja"},
    {"kode": "R18", "platform": "YouTube",   "jam": 3.0, "tujuan": "Hiburan"},
    {"kode": "R19", "platform": "Instagram", "jam": 3.5, "tujuan": "Komunikasi"},
    {"kode": "R20", "platform": "TikTok",    "jam": 5.0, "tujuan": "Hiburan"},
]


# ─── FUNGSI-FUNGSI ───
def tentukan_kategori(jam):
    """Mengelompokkan pengguna berdasarkan jam pakai medsos per hari."""
    if jam < 2:
        return "Ringan"
    elif jam <= 4:
        return "Sedang"
    else:
        return "Berat"


def hitung_statistik(daftar_jam):
    """Mengembalikan dictionary berisi min, max, rata-rata, dan median."""
    terurut = sorted(daftar_jam)
    n = len(terurut)
    if n % 2 == 1:
        median = terurut[n // 2]
    else:
        median = (terurut[n // 2 - 1] + terurut[n // 2]) / 2
    return {
        "min": min(daftar_jam),
        "max": max(daftar_jam),
        "rata": sum(daftar_jam) / n,
        "median": median,
    }


def hitung_frekuensi(data, kunci):
    """Menghitung berapa kali setiap nilai muncul pada kolom tertentu."""
    frekuensi = {}
    for d in data:
        nilai = d[kunci]
        if nilai in frekuensi:
            frekuensi[nilai] += 1
        else:
            frekuensi[nilai] = 1
    return frekuensi


def cetak_bar(judul, frekuensi):
    """Menampilkan grafik batang teks dari dictionary frekuensi."""
    print(f"\n {judul}")
    for nama in sorted(frekuensi, key=frekuensi.get, reverse=True):
        jumlah = frekuensi[nama]
        bar = "█" * jumlah
        print(f"  {nama:<11}: {bar} ({jumlah})")


# ─── PROSES ANALISIS ───
for d in responden:
    d["kategori"] = tentukan_kategori(d["jam"])

daftar_jam = [d["jam"] for d in responden]
stat = hitung_statistik(daftar_jam)
frek_platform = hitung_frekuensi(responden, "platform")
frek_tujuan = hitung_frekuensi(responden, "tujuan")
frek_kategori = hitung_frekuensi(responden, "kategori")

platform_teratas = max(frek_platform, key=frek_platform.get)
paling_lama = [d["kode"] for d in responden if d["jam"] == stat["max"]]
paling_singkat = [d["kode"] for d in responden if d["jam"] == stat["min"]]
di_atas_rata = [d for d in responden if d["jam"] > stat["rata"]]

# ─── OUTPUT: TABEL DATA ───
print("=" * 58)
print("   ANALISIS SURVEI MEDIA SOSIAL MAHASISWA")
print("=" * 58)
print(f"{'No':<4}{'Kode':<6}{'Platform':<12}{'Jam/Hari':>9}  {'Tujuan':<12}{'Kategori':<8}")
print("-" * 58)
for no, d in enumerate(responden, 1):
    print(f"{no:<4}{d['kode']:<6}{d['platform']:<12}{d['jam']:>9.1f}  {d['tujuan']:<12}{d['kategori']:<8}")

# ─── OUTPUT: RINGKASAN STATISTIK ───
print("\n" + "=" * 58)
print("   RINGKASAN STATISTIK (jam per hari)")
print("=" * 58)
print(f" Jumlah responden : {len(responden)} orang")
print(f" Terendah         : {stat['min']} jam ({', '.join(paling_singkat)})")
print(f" Tertinggi        : {stat['max']} jam ({', '.join(paling_lama)})")
print(f" Rata-rata        : {stat['rata']:.2f} jam")
print(f" Median           : {stat['median']} jam")
print(f" Di atas rata-rata: {len(di_atas_rata)} orang")
print(f" Platform terbanyak: {platform_teratas} ({frek_platform[platform_teratas]} orang)")

cetak_bar("PLATFORM FAVORIT:", frek_platform)
cetak_bar("TUJUAN PENGGUNAAN:", frek_tujuan)
cetak_bar("KATEGORI PENGGUNA:", frek_kategori)

# ─── KESIMPULAN ───
persen_berat = frek_kategori.get("Berat", 0) / len(responden) * 100
print("\n KESIMPULAN:")
if persen_berat >= 30:
    print(f"  {persen_berat:.0f}% responden termasuk pengguna berat (>4 jam/hari).")
    print("  Perlu edukasi digital detox dan penggunaan medsos yang bertujuan.")
elif persen_berat > 0:
    print(f"  {persen_berat:.0f}% responden pengguna berat, sebagian besar masih wajar.")
else:
    print("  Tidak ada pengguna berat, kebiasaan medsos responden tergolong sehat.")
print("=" * 58)
