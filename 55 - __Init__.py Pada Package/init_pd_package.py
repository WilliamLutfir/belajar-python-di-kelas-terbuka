import os
os.system('cls')

print('=== __Init__.py Pada Package ===')

print('- (init package tunggal) -')
import sains

hasil_tambah = sains.matematik4.tambah(1,2,3,4,45)
print(f'Hasil tambah = {hasil_tambah}')
hasil_fisika = sains.fisika.gaya(10,9.8)
print(f'Hasil fisika = {hasil_fisika}')
hasil_kali = sains.kali(1,3,4,5,6) # modul matematik4 sudah nempel di package sains!
print(f'Hasil kali = {hasil_kali}\n')


print('- (init package dengan struktur subpackage) -')
import sains

hasil_tambah = sains.matematika.dasar.tambah(1,2,3,4,45)
print(f'Hasil tambah = {hasil_tambah}')
hasil_fisika = sains.fisika.gaya(10,9.8)
print(f'Hasil fisika = {hasil_fisika}')
hasil_kali = sains.matematika.dasar.kali(1,3,4,5,6)
print(f'Hasil kali = {hasil_kali}\n')


print('- (init package dengan struktur subpackage dengan keyword __all__) -')
from sains import * # (*) -> akan memanggil keyword __all__

hasil_tambah = matematika.dasar.tambah(1,2,3,4,45)
print(f'Hasil tambah = {hasil_tambah}')
hasil_fisika = fisika.gaya(10,9.8)
print(f'Hasil fisika = {hasil_fisika}')
hasil_kali = matematika.dasar.kali(1,3,4,5,6)
print(f'Hasil kali = {hasil_kali}\n')


print('- (init package dengan struktur subpackage pt.2) -')
import sains
from sains.matematika import dasar
from sains.matematika import saintifik

hasil_tambah = dasar.tambah(1,2,3,4,45) # modul dasar sudah nempel di package matematika & package sains!
print(f'Hasil tambah = {hasil_tambah}')
hasil_fisika = sains.fisika.gaya(10,9.8)
print(f'Hasil fisika = {hasil_fisika}')
hasil_kali = dasar.kali(1,3,4,5,6) # modul dasar sudah nempel di package matematika & package sains!
print(f'Hasil kali = {hasil_kali}')
pangkat_3 = saintifik.pangkat(3) # modul saintifik sudah nempel di package matematika & package sains!
print(f'Hasil pangkat 3 = {pangkat_3(5)}\n')