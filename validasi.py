#validasi.py digunakan untuk memeriksa kelengkapan input laporan
#agar data yang disimpan sesuai dengan ketentuan

def validasi_laporan(lokasi, jenis_sampah, deskripsi):
    if not lokasi.strip():
        raise ValueError("Lokasi laporan todak boleh kosng")
    if not jenis_sampah.strip():
        raise ValueError("Jenis sampah hapus dipilih terlebih dahulu")
    if not deskripsi.strip():
        raise ValueError("Deskripsi laporan harus diisi, tidak boleh kosong")
    return True