#file utama untuk user interface atau antar muka aplikasi

import tkinter as tk
from tkinter import ttk, messagebox
from models import LaporanSampah
from storage import muat_laporan, simpan_laporan
from validasi import validasi_laporan
from services import cari_laporan, urutkan_laporan
from tkinter import messagebox

class EcoCampusUI:
    #Class utama untuk mengatur antarmuka aplikasi EcoCampus.

    def __init__(self, root):
        self.root = root
        self.root.title("EcoCampus")
        self.root.geometry("1100x700")
        self.root.configure(bg="#F1F8F4")

        # Akun contoh untuk pengujian
        self.akun_mahasiswa = {
            "mahasiswa": "mhs123",
        }
        self.akun_admin = {
            "admin": "admin123"
        }
        self.buat_login()

    def bersihkan_jendela(self):
        #Menghapus seluruh widget pada jendela
        for widget in self.root.winfo_children():
            widget.destroy()

    def buat_login(self):
       #Membuat halaman login dengan form berbentuk card
        self.bersihkan_jendela()
        self.root.title("EcoCampus - Login")

        # Pertahankan ukuran jendela yang nyaman
        self.root.geometry("1100x700")
        self.root.resizable(True, True)
        self.root.configure(bg="#F1F8F4")

        # Header
        header = tk.Frame(
            self.root,
            bg="#2E7D32",
            height=120
        )
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(
            header,
            text="EcoCampus",
            font=("Arial", 27, "bold"),
            bg="#2E7D32",
            fg="white"
        ).pack(pady=(22, 5))
        tk.Label(
            header,
            text="Sistem Pelaporan dan Pengelolaan Sampah",
            font=("Arial", 10),
            bg="#2E7D32",
            fg="white"
        ).pack()

        # Area utama
        area = tk.Frame(
            self.root,
            bg="#F1F8F4"
        )
        area.pack(fill="both", expand=True)

        # Canvas untuk kartu login dan bayangan
        canvas = tk.Canvas(
            area,
            width=540,
            height=440,
            bg="#F1F8F4",
            highlightthickness=0
        )
        canvas.place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        def rounded_rectangle(x1, y1, x2, y2, radius, **kwargs):
            points = [
                x1 + radius, y1,
                x2 - radius, y1,
                x2, y1,
                x2, y1 + radius,
                x2, y2 - radius,
                x2, y2,
                x2 - radius, y2,
                x1 + radius, y2,
                x1, y2,
                x1, y2 - radius,
                x1, y1 + radius,
                x1, y1
            ]
            return canvas.create_polygon(
                points,
                smooth=True,
                splinesteps=36,
                **kwargs
            )

        # Bayangan kartu
        rounded_rectangle(
            25, 25, 515, 425, 25,
            fill="#D5E1D8",
            outline=""
        )

        # Kartu utama
        rounded_rectangle(
            15, 15, 505, 415, 25,
            fill="white",
            outline=""
        )

        # Isi form
        frame = tk.Frame(
            canvas,
            bg="white",
            padx=35,
            pady=20
        )
        canvas.create_window(
            260,
            215,
            window=frame,
            width=440,
            height=360
        )
        tk.Label(
            frame,
            text="Selamat Datang!",
            font=("Arial", 21, "bold"),
            bg="white",
            fg="#2E7D32"
        ).pack(pady=(5, 5))
        tk.Label(
            frame,
            text="Silakan masuk ke akun Anda",
            font=("Arial", 10),
            bg="white",
            fg="gray"
        ).pack(pady=(0, 25))
        tk.Label(
            frame,
            text="Username",
            bg="white",
            font=("Arial", 10, "bold")
        ).pack(anchor="w")

        self.input_username = ttk.Entry(
            frame,
            font=("Arial", 11)
        )
        self.input_username.pack(
            fill="x",
            ipady=7,
            pady=(7, 18)
        )
        tk.Label(
            frame,
            text="Password",
            bg="white",
            font=("Arial", 10, "bold")
        ).pack(anchor="w")

        self.input_password = ttk.Entry(
            frame,
            show="*",
            font=("Arial", 11)
        )
        self.input_password.pack(
            fill="x",
            ipady=7,
            pady=(7, 25)
        )
        tk.Button(
            frame,
            text="LOGIN",
            command=self.proses_login,
            bg="#2E7D32",
            fg="white",
            font=("Arial", 11, "bold"),
            pady=10,
            cursor="hand2",
            relief="flat",
            activebackground="#1B5E20",
            activeforeground="white"
        ).pack(fill="x")
        self.input_username.focus()

    def proses_login(self):
        #Memeriksa akun dan menentukan jenis pengguna

        username = self.input_username.get().strip()
        password = self.input_password.get()

        if not username or not password:
            messagebox.showwarning(
                "Peringatan",
                "Username dan password harus diisi."
            )
            return
        if (
            username in self.akun_mahasiswa
            and self.akun_mahasiswa[username] == password
        ):
            self.role = "Mahasiswa"
            self.username = username
            self.buka_aplikasi()
            return
        if (
            username in self.akun_admin
            and self.akun_admin[username] == password
        ):
            self.role = "Admin"
            self.username = username
            self.buka_aplikasi()
            return

        messagebox.showerror(
            "Login Gagal",
            "Username atau password salah."
        )

    def buka_aplikasi(self):
        #Membuat tampilan utama dengan sidebar

        self.bersihkan_jendela()
        self.root.title("EcoCampus - Dashboard")
        self.root.geometry("1100x700")
        self.root.resizable(True, True)

        # Memuat data laporan
        self.daftar_laporan = muat_laporan()

        # Membuat sidebar
        self.sidebar = tk.Frame(
            self.root,
            bg="#1B5E20",
            width=230
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # Area isi halaman
        self.konten = tk.Frame(
            self.root,
            bg="#F1F8F4"
        )
        self.konten.pack(
            side="right",
            fill="both",
            expand=True
        )
        tk.Label(
            self.sidebar,
            text="EcoCampus",
            font=("Arial", 22, "bold"),
            bg="#1B5E20",
            fg="white"
        ).pack(pady=(30, 5))
        tk.Label(
            self.sidebar,
            text="SMART ENVIRONMENT",
            font=("Arial", 8, "bold"),
            bg="#1B5E20",
            fg="#C8E6C9"
        ).pack(pady=(0, 30))

        self.buat_menu(
            "Beranda",
            self.tampilkan_beranda
        )
        if self.role == "Mahasiswa":
            self.buat_menu( 
                "Dashboard Mahasiswa",
                self.tampilkan_dashboard_mahasiswa
            )
        else:
            self.buat_menu(
                "Dashboard Admin",
                self.tampilkan_dashboard_admin
            )
        # Informasi pengguna
        tk.Label(
            self.sidebar,
            text=f"Login sebagai:\n{self.username}",
            font=("Arial", 10),
            bg="#1B5E20",
            fg="white"
        ).pack(side="bottom", pady=20)
        # Tombol Logout
        tk.Button(
            self.sidebar,
            text="Logout",
            command=self.logout,
            bg="#C62828",
            fg="white",
            font=("Arial", 10, "bold"),
            width=18,
            pady=7
        ).pack(side="bottom", pady=5)
        self.tampilkan_beranda()

    def buat_menu(self, nama, perintah):
        #Membuat tombol navigasi pada sidebar

        tk.Button(
            self.sidebar,
            text=nama,
            command=perintah,
            bg="#1B5E20",
            fg="white",
            activebackground="#388E3C",
            activeforeground="white",
            font=("Arial", 10),
            anchor="w",
            relief="flat",
            padx=20,
            pady=12,
            cursor="hand2"
        ).pack(fill="x", padx=10, pady=3)

    def bersihkan_konten(self):
        #Menghapus isi halaman sebelum berpindah menu

        for widget in self.konten.winfo_children():
            widget.destroy()

    def tampilkan_beranda(self):
        #Menampilkan ringkasan laporan pada halaman Beranda

        self.bersihkan_konten()

        # Data sesuai jenis pengguna
        if self.role == "Mahasiswa":
            data = [
                laporan for laporan in self.daftar_laporan
                if laporan.npm == self.username
            ]
        else:
            data = self.daftar_laporan.copy()

        tk.Label(
            self.konten,
            text="Beranda",
            font=("Arial", 22, "bold"),
            bg="#F1F8F4",
            fg="#1B5E20"
        ).pack(anchor="w", padx=25, pady=(25, 5))
        tk.Label(
            self.konten,
            text="Ringkasan laporan sampah EcoCampus",
            font=("Arial", 10),
            bg="#F1F8F4",
            fg="gray"
        ).pack(anchor="w", padx=25, pady=(0, 20))

        # Menghitung jumlah laporan
        total = len(data)
        menunggu = sum(
            1 for laporan in data
            if laporan.status == "Menunggu Penanganan"
        )
        diproses = sum(
            1 for laporan in data
            if laporan.status == "Sedang Diproses"
        )
        selesai = sum(
            1 for laporan in data
            if laporan.status == "Selesai"
        )

        # Membuat kartu statistik
        frame_statistik = tk.Frame(
            self.konten,
            bg="#F1F8F4"
        )
        frame_statistik.pack(fill="x", padx=20)
        statistik = [
            ("Total Laporan", total, "#2E7D32"),
            ("Menunggu", menunggu, "#E69B25"),
            ("Diproses", diproses, "#2878B5"),
            ("Selesai", selesai, "#269B55")
        ]
        for judul, jumlah, warna in statistik:
            kartu = tk.Frame(
                frame_statistik,
                bg="white",
                padx=15,
                pady=15
            )
            kartu.pack(
                side="left",
                fill="both",
                expand=True,
                padx=5
            )
            tk.Label(
                kartu,
                text=judul,
                font=("Arial", 9),
                bg="white",
                fg="gray"
            ).pack(anchor="w")
            tk.Label(
                kartu,
                text=str(jumlah),
                font=("Arial", 23, "bold"),
                bg="white",
                fg=warna
            ).pack(anchor="w", pady=(5, 0))

        # Tabel laporan
        tk.Label(
            self.konten,
            text="Daftar Laporan",
            font=("Arial", 14, "bold"),
            bg="#F1F8F4",
            fg="#1B5E20"
        ).pack(anchor="w", padx=25, pady=(25, 10))
        frame_tabel = tk.Frame(
            self.konten,
            bg="white"
        )
        frame_tabel.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(0, 20)
        )
        kolom = (
            "id",
            "lokasi",
            "jenis",
            "deskripsi",
            "status"
        )
        tabel = ttk.Treeview(
            frame_tabel,
            columns=kolom,
            show="headings"
        )
        judul_kolom = {
            "id": "ID",
            "lokasi": "Lokasi",
            "jenis": "Jenis Sampah",
            "deskripsi": "Deskripsi",
            "status": "Status"
        }
        ukuran_kolom = {
            "id": 45,
            "lokasi": 100,
            "jenis": 100,
            "deskripsi": 200,
            "status": 150
        }
        for nama in kolom:
            tabel.heading(
                nama,
                text=judul_kolom[nama]
            )
            tabel.column(
                nama,
                width=ukuran_kolom[nama],
                anchor="center"
            )
        for laporan in data:
            tabel.insert(
                "",
                tk.END,
                values=(
                    laporan.id_laporan,
                    laporan.lokasi,
                    laporan.jenis_sampah,
                    laporan.deskripsi,
                    laporan.status
                )
            )
        tabel.pack(
            fill="both",
            expand=True,
            padx=5,
            pady=5
        )

    def tampilkan_dashboard_mahasiswa(self):
        #Menampilkan dashboard mahasiswa yang berisikan form pembuatan laporan dan tabel laporan mahasiswa

        self.bersihkan_konten()
        tk.Label(
            self.konten,
            text="Dashboard Mahasiswa",
            font=("Arial", 22, "bold"),
            bg="#F1F8F4",
            fg="#1B5E20"
        ).pack(anchor="w", padx=25, pady=(20, 5))
        tk.Label(
            self.konten,
            text=f"Selamat datang, {self.username}!",
            font=("Arial", 12),
            bg="#F1F8F4"
        ).pack(anchor="w", padx=25, pady=(0, 15))

        # Form pembuatan laporan
        frame_form = tk.LabelFrame(
            self.konten,
            text="Buat Laporan Sampah",
            font=("Arial", 11, "bold"),
            bg="#F1F8F4",
            padx=15,
            pady=10
        )
        frame_form.pack(fill="x", padx=25, pady=5)
        tk.Label(
            frame_form,
            text="Lokasi:",
            bg="#F1F8F4"
        ).grid(row=0, column=0, sticky="w", pady=5)

        combo_lokasi = ttk.Combobox(
            frame_form,
            values=[
                "GIK A",
                "GIK B",
                "GIK C",
                "GIK L2",
                "Toilet L1",
                "Toilet L2",
                "Halaman Jurusan"
            ],
            state="readonly",
            width=30
        )
        combo_lokasi.grid(row=0, column=1, sticky="w", padx=10, pady=5)

        tk.Label(
            frame_form,
            text="Jenis Sampah:",
            bg="#F1F8F4"
        ).grid(row=1, column=0, sticky="w", pady=5)

        combo_jenis = ttk.Combobox(
            frame_form,
            values=[
                "Plastik",
                "Kertas",
                "Botol Plastik",
                "Sampah Organik",
                "Lainnya"
            ],
            state="readonly",
            width=30
        )
        combo_jenis.grid(row=1, column=1, sticky="w", padx=10, pady=5)

        tk.Label(
            frame_form,
            text="Deskripsi:",
            bg="#F1F8F4"
        ).grid(row=2, column=0, sticky="nw", pady=5)
        input_deskripsi = tk.Text(
            frame_form,
            width=45,
            height=3,
            font=("Arial", 10)
        )
        input_deskripsi.grid(
            row=2,
            column=1,
            sticky="w",
            padx=10,
            pady=5
        )

        # Fungsi untuk menyimpan laporan
        def kirim_laporan():
            lokasi = combo_lokasi.get()
            jenis = combo_jenis.get()
            deskripsi = input_deskripsi.get("1.0", tk.END).strip()
            try:
                validasi_laporan(
                    lokasi,
                    jenis,
                    deskripsi
                )
                if lokasi not in combo_lokasi["values"]:
                    raise ValueError("Lokasi tidak tersedia.")
                if jenis not in combo_jenis["values"]:
                    raise ValueError("Jenis sampah tidak tersedia.")
                id_baru = max(
                    [
                        laporan.id_laporan
                        for laporan in self.daftar_laporan
                    ],
                    default=0
                ) + 1
                laporan = LaporanSampah(
                    id_baru,
                    self.username,
                    lokasi,
                    jenis,
                    deskripsi
                )
                self.daftar_laporan.append(laporan)
                simpan_laporan(self.daftar_laporan)
                messagebox.showinfo(
                    "Berhasil",
                    "Laporan sampah berhasil dikirim!"
                )
                combo_lokasi.set("")
                combo_jenis.set("")
                input_deskripsi.delete("1.0", tk.END)
                tampilkan_laporan_saya()
            except ValueError as error:
                messagebox.showwarning(
                    "Peringatan",
                    str(error)
                )
        tk.Button(
            frame_form,
            text="Kirim Laporan",
            command=kirim_laporan,
            bg="#2E7D32",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=15,
            pady=7,
            cursor="hand2"
        ).grid(row=3, column=1, sticky="w", padx=10, pady=10)

        # Bagian tabel laporan mahasiswa
        tk.Label(
            self.konten,
            text="Laporan Saya",
            font=("Arial", 14, "bold"),
            bg="#F1F8F4",
            fg="#1B5E20"
        ).pack(anchor="w", padx=25, pady=(15, 8))
        frame_tabel = tk.Frame(
            self.konten,
            bg="#F1F8F4"
        )
        frame_tabel.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(0, 15)
        )
        kolom = (
            "id",
            "lokasi",
            "jenis",
            "deskripsi",
            "status"
        )
        tabel = ttk.Treeview(
            frame_tabel,
            columns=kolom,
            show="headings",
            height=8
        )
        tabel.heading("id", text="ID")
        tabel.heading("lokasi", text="Lokasi")
        tabel.heading("jenis", text="Jenis Sampah")
        tabel.heading("deskripsi", text="Deskripsi")
        tabel.heading("status", text="Status")
        tabel.column("id", width=50, anchor="center")
        tabel.column("lokasi", width=120)
        tabel.column("jenis", width=120)
        tabel.column("deskripsi", width=220)
        tabel.column("status", width=160)
        tabel.pack(fill="both", expand=True)

        # Menampilkan laporan milik mahasiswa yang login
        def tampilkan_laporan_saya():
            for item in tabel.get_children():
                tabel.delete(item)
            for laporan in self.daftar_laporan:
                if laporan.npm == self.username:
                    tabel.insert(
                        "",
                        "end",
                        values=(
                            laporan.id_laporan,
                            laporan.lokasi,
                            laporan.jenis_sampah,
                            laporan.deskripsi,
                            laporan.status
                        )
                    )
        tampilkan_laporan_saya()

    def tampilkan_dashboard_admin(self):
        #Menampilkan dashboard admin yang berisikan seluruh laporan dan fitur pengelolaan laporan admin

        self.bersihkan_konten()
        tk.Label(
            self.konten,
            text="Dashboard Admin",
            font=("Arial", 22, "bold"),
            bg="#F1F8F4",
            fg="#1B5E20"
        ).pack(anchor="w", padx=25, pady=20)

        # Bagian pencarian dan pengurutan
        frame_cari = tk.Frame(self.konten, bg="#F1F8F4")
        frame_cari.pack(fill="x", padx=25, pady=10)
        tk.Label(
            frame_cari,
            text="Cari Laporan:",
            bg="#F1F8F4",
            font=("Arial", 10)
        ).pack(side="left", padx=5)
        entry_cari = tk.Entry(frame_cari, width=25)
        entry_cari.pack(side="left", padx=5)
        tk.Label(
            frame_cari,
            text="Urutkan:",
            bg="#F1F8F4"
        ).pack(side="left", padx=5)

        combo_urut = ttk.Combobox(
            frame_cari,
            values=["ID Laporan", "Lokasi", "Jenis Sampah"],
            state="readonly",
            width=18
        )
        combo_urut.current(0)
        combo_urut.pack(side="left", padx=5)

        combo_arah = ttk.Combobox(
            frame_cari,
            values=["Terkecil ke Terbesar", "Terbesar ke Terkecil"],
            state="readonly",
            width=23
        )
        combo_arah.current(0)
        combo_arah.pack(side="left", padx=5)

        # Tabel seluruh laporan
        frame_tabel = tk.Frame(self.konten, bg="#F1F8F4")
        frame_tabel.pack(fill="both", expand=True, padx=25, pady=10)
        kolom = (
            "id_laporan",
            "lokasi",
            "jenis_sampah",
            "deskripsi",
            "status"
        )
        tabel = ttk.Treeview(
            frame_tabel,
            columns=kolom,
            show="headings",
            height=12
        )
        tabel.heading("id_laporan", text="ID")
        tabel.heading("lokasi", text="Lokasi")
        tabel.heading("jenis_sampah", text="Jenis Sampah")
        tabel.heading("deskripsi", text="Deskripsi")
        tabel.heading("status", text="Status")
        tabel.column("id_laporan", width=45, anchor="center")
        tabel.column("lokasi", width=110)
        tabel.column("jenis_sampah", width=110)
        tabel.column("deskripsi", width=180)
        tabel.column("status", width=150)
        tabel.pack(fill="both", expand=True)

        # Menampilkan data ke tabel
        def tampilkan_data(data):
            for item in tabel.get_children():
                tabel.delete(item)
            for laporan in data:
                tabel.insert(
                    "",
                    "end",
                    values=(
                        laporan.id_laporan,
                        laporan.lokasi,
                        laporan.jenis_sampah,
                        laporan.deskripsi,
                        laporan.status
                    )
                )
        # Pencarian laporan
        def cari_data():
            kata_kunci = entry_cari.get().strip()
            if kata_kunci:
                hasil = cari_laporan(
                    self.daftar_laporan,
                    kata_kunci
                )
            else:
                hasil = self.daftar_laporan
            tampilkan_data(hasil)

        # Pengurutan laporan
        def urutkan_data():
            pilihan = combo_urut.get()
            if pilihan == "ID Laporan":
                kunci = "id_laporan"
            elif pilihan == "Lokasi":
                kunci = "lokasi"
            else:
                kunci = "jenis_sampah"
            reverse = (
                combo_arah.get() == "Terbesar ke Terkecil"
            )
            hasil = urutkan_laporan(
                self.daftar_laporan,
                kunci,
                reverse
            )
            tampilkan_data(hasil)

        tk.Button(
            frame_cari,
            text="Cari",
            command=cari_data,
            bg="#2E7D32",
            fg="white"
        ).pack(side="left", padx=5)
        tk.Button(
            frame_cari,
            text="Urutkan",
            command=urutkan_data,
            bg="#1976D2",
            fg="white"
        ).pack(side="left", padx=5)
        tk.Button(
            frame_cari,
            text="Tampilkan Semua",
            command=lambda: tampilkan_data(self.daftar_laporan),
            bg="#757575",
            fg="white"
        ).pack(side="left", padx=5)

        # Bagian perubahan status
        frame_status = tk.LabelFrame(
            self.konten,
            text="Ubah Status Laporan",
            font=("Arial", 11, "bold"),
            bg="#F1F8F4",
            padx=10,
            pady=10
        )
        frame_status.pack(fill="x", padx=25, pady=10)

        tk.Label(
            frame_status,
            text="Status Baru:",
            bg="#F1F8F4"
        ).pack(side="left", padx=5)

        combo_status = ttk.Combobox(
            frame_status,
            values=[
                "Menunggu Penanganan",
                "Sedang Diproses",
                "Selesai"
            ],
            state="readonly",
            width=25
        )
        combo_status.pack(side="left", padx=5)

        #Fungsi untuk perubahan status laporan
        def ubah_status():
            pilihan = tabel.selection()

            if not pilihan:
                messagebox.showwarning(
                    "Peringatan",
                    "Pilih laporan yang ingin diubah statusnya."
                )
                return
            status_baru = combo_status.get()
            if not status_baru:
                messagebox.showwarning(
                    "Peringatan",
                    "Pilih status terlebih dahulu."
                )
                return
            data = tabel.item(pilihan[0], "values")
            id_pilihan = int(data[0])
            for laporan in self.daftar_laporan:
                if laporan.id_laporan == id_pilihan:
                    laporan.status = status_baru
                    break
            simpan_laporan(self.daftar_laporan)
            tampilkan_data(self.daftar_laporan)

            messagebox.showinfo(
                "Berhasil",
                "Status laporan berhasil diperbarui."
            )

        tk.Button(
            frame_status,
            text="Simpan Status",
            command=ubah_status,
            bg="#2E7D32",
            fg="white",
            padx=10
        ).pack(side="left", padx=10)

        # Menampilkan seluruh laporan saat halaman dibuka
        tampilkan_data(self.daftar_laporan)

    def logout(self): #Untuk mengeluarkan pengguna dan akan kembali ke halaman login
        self.buat_login()