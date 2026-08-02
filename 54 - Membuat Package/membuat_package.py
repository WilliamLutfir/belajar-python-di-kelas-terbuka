import os
os.system('cls')

import time
t_mulai = time.time()

print("=== Membuat Package ===")
import sains.matematika
from sains import fisika
from sains.fisika import gaya as force

hasil_tambah = sains.matematika.tambah(1,2,3,4,5)
print(f"Hasil penjumlahan dari package sains = {hasil_tambah}\n")

gaya = fisika.gaya(90, 10)
print(f"Gaya adalah {gaya}")
gaya = force(90, 10)
print(f"Gaya adalah {gaya}")


t_selesai = time.time()
print(f"\n\nWaktu eksekusi = {t_selesai - t_mulai} detik!")