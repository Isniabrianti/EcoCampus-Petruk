# File: test_services.py
# Berisi pengujian unit untuk fungsi pencarian
# dan pengurutan laporan sampah EcoCampus.

import unittest

from models import LaporanSampah
from services import cari_laporan, urutkan_laporan

class TestLaporanSampah(unittest.TestCase):
#Class untuk menguji fungsi pencarian dan pengurutan laporan

    def setUp(self):
    #Menyiapkan data laporan sebelum setiap pengujian.

        self.daftar_laporan = [
            LaporanSampah(
                3, "2517052039", "GIK A",
                "Plastik", "Botol plastik"
            ),
            LaporanSampah(
                1, "2517052044", "GIK B",
                "Sampah Organik", "Sisa makanan"
            ),
            LaporanSampah(
                2, "2517052038", "Toilet L2",
                "Lainnya", "Tisu bekas"
            )
        ]

    def test_cari_laporan_lokasi(self):
    #Menguji pencarian laporan berdasarkan lokasi

        hasil = cari_laporan(
            self.daftar_laporan,
            "GIK A"
        )
        self.assertEqual(len(hasil), 1)
        self.assertEqual(hasil[0].lokasi, "GIK A")

    def test_cari_laporan_jenis_sampah(self):
    #Menguji pencarian laporan berdasarkan jenis sampah

        hasil = cari_laporan(
            self.daftar_laporan,
            "Plastik"
        )
        self.assertEqual(len(hasil), 1)
        self.assertEqual(
            hasil[0].jenis_sampah,
            "Plastik"
        )

    def test_urutkan_id_ascending(self):
    #Menguji pengurutan ID dari terkecil ke terbesar

        hasil = urutkan_laporan(
            self.daftar_laporan,
            "id_laporan"
        )
        daftar_id = [
            laporan.id_laporan for laporan in hasil
        ]
        self.assertEqual(daftar_id, [1, 2, 3])

    def test_urutkan_lokasi(self):
    #Menguji pengurutan lokasi secara alfabetis

        hasil = urutkan_laporan(
            self.daftar_laporan,
            "lokasi"
        )
        daftar_lokasi = [
            laporan.lokasi for laporan in hasil
        ]
        self.assertEqual(
            daftar_lokasi,
            ["GIK A", "GIK B", "Toilet L2"]
        )

    def test_urutkan_id_descending(self):
    #Menguji pengurutan ID dari terbesar ke terkecil

        hasil = urutkan_laporan(
            self.daftar_laporan,
            "id_laporan",
            reverse=True
        )
        daftar_id = [
            laporan.id_laporan for laporan in hasil
        ]
        self.assertEqual(daftar_id, [3, 2, 1])

if __name__ == "__main__":
    unittest.main()