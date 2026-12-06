#modul services digunakan untuk pencarian, pengurutan, dan perhitungan jumlah laporan

#fungsi untuk mencari laporan dengan kata kunci id, lokasi, jenis sampah dan deskripsi
def cari_laporan(daftar_laporan, kata_kunci): 
    hasil_pencarian = []
    kata_kunci = kata_kunci.lower()

    for laporan in daftar_laporan:
        if( kata_kunci in str(laporan.id_laporan).lower()
           or kata_kunci in laporan.lokasi.lower()
           or kata_kunci in laporan.jenis_sampah.lower()
           or kata_kunci in laporan.deskripsi.lower()):
            hasil_pencarian.append(laporan)
    return hasil_pencarian

#fungsi untuk mengurutkan laporan sampah berdasarkan id laporan, lokasi, atau jenis sampah
def urutkan_laporan(
        daftar_laporan,
        kunci = "id_laporan",
        reverse = False
):
    hasil = daftar_laporan.copy()
    if kunci == "id_laporan":
        ambil_nilai = lambda laporan: laporan.id_laporan
    elif kunci == "lokasi":
        ambil_nilai = lambda laporan: laporan.lokasi.lower()
    elif kunci == "jenis_sampah":
        ambil_nilai = lambda laporan: laporan.jenis_sampah.lower()
    else:
        raise ValueError("Pengurutan tidak tersedia")

    n = len(hasil)
    for i in range(n):
        for j in range(0, n - i - 1):
            nilai_pertama = ambil_nilai(hasil[j])
            nilai_kedua = ambil_nilai(hasil[j+1])
            if reverse:
                kondisi = nilai_pertama < nilai_kedua
            else:
                kondisi = nilai_pertama > nilai_kedua
            if kondisi:
                hasil[j], hasil[j+1] = (hasil[j+1], hasil[j])
    return hasil

#fungsi untuk menghitung jumlah keseluruhan laporan menggunakan *args
def hitung_total(*args):
    total = 0

    for daftar in args:
        total += len(daftar)
    return total