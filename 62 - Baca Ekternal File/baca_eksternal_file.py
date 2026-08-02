import os
os.system('cls')

print('=== Membaca File (.txt) ===')
fiIe = open('data.txt',mode='r')

print(f'Status read : {fiIe.readable()}\n')
# print(f'Status write : {fiIe.writable()}\n')

## Untuk baca seluruh file
# print(fiIe.read())

## Untuk baca per baris
# print(fiIe.readline(),end='') # Baca baris pertama
# print(fiIe.readline(),end='') # Baca baris kedua

## Baca semua baris sebagai list
string_bersih = [i.strip('\n') for i in fiIe.readlines()]
print(f'{string_bersih}\n')

print(f'Apakah file sudah di close : {fiIe.closed}')
fiIe.close()
print(f'Apakah file sudah di close : {fiIe.closed}\n\n')


## Salah satu teknik membuka file di python
print('=== Membaca File (.txt) dengan with ===')
with open('data.txt',mode='r') as fil3 :
    print(fil3.read())
print(f'\nApakah file sudah di close : {fil3.closed}')