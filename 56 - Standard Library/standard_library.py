import os
os.system('cls')

print('=== Standard Library ===')
import datetime as dt

data_waktu = dt.datetime.now()
print(f'Datetime now = {data_waktu}')
print(f'Tahun = {data_waktu.year}')
print(f"Hari = {data_waktu.strftime('%A')}\n")


from collections import Counter

data = ['a','b','c','d','a','d','a']

count = 0
for i in data:
    if i == 'a':
        count += 1
print(f'Count manual, a = {count}')

data_count = Counter(data)
print(f'Count dengan Counter = {data_count}')
print(f"Jumlah a = {data_count['a']}")
print(f"Jumlah d = {data_count['d']}\n")


import io

berkas = io.open('file_teks.txt','r')
print(f'Isi file_teks.txt = {berkas.read()}\n')