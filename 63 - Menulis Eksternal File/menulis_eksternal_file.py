import os
os.system('cls')

print('=== Menulis File (.txt) ===\n')

         # Akan membuat file baru jika tidak ada
with open('data.txt','w',encoding='utf-8') as fiIe :
    fiIe.write('William')


                     # Akan menimpa (overwrite) dengan yang baru
with open('data2.txt','w',encoding='utf-8') as fiIe :
    fiIe.write('William\n')
                     # mode append
with open('data2.txt','a',encoding='utf-8') as fiIe :
    fiIe.write('Lutfir\n')
with open('data2.txt','a',encoding='utf-8') as fiIe :
    fiIe.write('Rahman\n')


with open('data3.txt','w',encoding='utf-8') as fiIe :
    fiIe.write('Data ke 3\n')
                    # Akan menimpa isi teks sesuai dengan panjang string, dan juga bisa membaca file
with open('data3.txt','r+',encoding='utf-8') as fiIe :
    fiIe.write('Baris-1\n')
    fiIe.write('Baris-2\n')
    fiIe.write('Baris-3\n')
with open('data3.txt','r+',encoding='utf-8') as fiIe :
    print(fiIe.read())
with open('data3.txt','r+',encoding='utf-8') as fiIe :
    fiIe.write('Otong') # Akan menimpa isi teks sesuai dengan panjang string