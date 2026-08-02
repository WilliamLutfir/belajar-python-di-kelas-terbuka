import os
os.system('cls')

print('=== Membuat Module ===')
print('- (Import biasa) -')
import matematika

hasil_tambah = matematika.tambah(1, 2, 3, 4, 5)
print(f'Hasil tambah {':':>4} {hasil_tambah}')

hasil_kali = matematika.kali(1, 2, 3, 4, 5)
print(f'Hasil kali {':':>6} {hasil_kali}')

pangkat_3 = matematika.pangkat(3)
print(f'Hasil pangkat 3 : {pangkat_3(3)}\n')


print('- (Dgn menggunakan from) -')
from matematika import tambah, kali, pangkat
                     # Untuk mengabil semua fungsi
from matematika import *

hasil_tambah = tambah(1, 2, 3, 4, 5)
print(f'Hasil tambah {':':>4} {hasil_tambah}')

hasil_kali = kali(1, 2, 3, 4, 5)
print(f'Hasil kali {':':>6} {hasil_kali}')

pangkat_3 = pangkat(3)
print(f'Hasil pangkat 3 : {pangkat_3(3)}\n')


print('- (Dgn menggunakan alias) -')
import matematika as mtk

from matematika import tambah as tmbh
from matematika import kali as kl
from matematika import pangkat as pngkt

hasil_tambah = tmbh(1, 2, 3, 4, 5)
print(f'Hasil tambah {':':>4} {hasil_tambah}')

hasil_kali = mtk.kali(1, 2, 3, 4, 5)
print(f'Hasil kali {':':>6} {hasil_kali}')

pangkat_3 = pngkt(3)
print(f'Hasil pangkat 3 : {pangkat_3(3)}\n')