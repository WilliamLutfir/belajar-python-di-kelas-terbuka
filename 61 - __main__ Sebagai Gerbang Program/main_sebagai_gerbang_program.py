import os
os.system('cls')

# __main__ adalah top level code environment
print('=== __main__ Sebagai Gerbang Program ===\n')

# __name__ == "__main__" akan terjadi jika ada di program utama

## __name__ pada file program utama
print(f"Nilai __name__ pd main.py adalah = '{__name__}'\n")

## __name__ pada file program eksternal
import fungsi

# Deklarasi
def fungsi_tambah(a:int, b:int)->int:
    return a+b

# Fungsi utama
if __name__ == '__main__':
    angka1 = 5
    angka2 = 10
    print(f'Hasil tambah = {fungsi_tambah(angka1,angka2)}')

## Import package
import package