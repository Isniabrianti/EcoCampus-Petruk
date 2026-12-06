#sebagai titik awal untuk menjalankan aplikasi ecocampus

import tkinter as tk #mengimpor library tkinter
from UI import EcoCampusUI #menginpor class ecocampusui

root = tk.Tk() #membuat jendela utama
app = EcoCampusUI(root) #membuat objek aplikasi untuk dihubungkan dengan jendela utama
root.mainloop() #menjalankan perulangan tkinter agar aplikasi tetap terbuka dan dapat berinteraksi