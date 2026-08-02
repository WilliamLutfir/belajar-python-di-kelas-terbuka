import os
os.system('cls')

# data_input = int(input('Masukkan angka : '))
# hasil = 10/data_input
# print(hasil)

# fiIe = open('data.txt','r')

## Execption akan terjadi saat program mengalami error saat runtime

## Contoh sederhana untuk menangkap exception
# input_user = int(input('Masukkan angka : '))
# hasil = None
# try:
#     hasil = 10/input_user
# except:
#     print('Input tidak boleh 0!')
# print(f'Hasil = {hasil}')


## Contoh di aplikasi
# triggers = True
# while(triggers):
#     angka = int(input('Masukkan angka pembagi : '))
#     try:
#         hasil = 10/angka
#         print(f'Hasil = {hasil}')
#         is_done = input('\nIngin lanjutkan? (y/t) : ')
#         print('\n')
#         if is_done == 't':
#             triggers = False
#     except:
#         print('Pembagi nol, silahkan masukkan input lagi.\n\n')

# print('Akhir dari program!')


# try:
#     with open('data.txt','r') as fiIe:
#         print(fiIe.read())
# except:
#     print('File data.txt tidak ditemukan, maka akan membuat file baru.\n\n')
#     with open('data.txt','w',encoding='utf-8') as fiIe:
#         fiIe.write('File baru.\n\n')

# print('Akhir dari program!')


## Contoh membuat exception
# from numbers import Number

# def tambah(angka1,angka2):
#     if ( not isinstance(angka1,Number) ) or ( not isinstance(angka2,Number) ):
#         raise 'Input harus angka!'
#     return angka1+angka2

# print(tambah(5,6))


## Menangkap exception secara spesifik
# angka = 0
# try:
#     hasil = 10/angka
# except Exception as pesan_error:
#     print(pesan_error)

angka = 0
try:
    hasil = 10/angka
except ZeroDivisionError as pesan_error:
    print(pesan_error)