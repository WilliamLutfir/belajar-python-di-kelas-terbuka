import os
os.system('cls')
# os.system('clear')

print('=== Import Statement ===')
# Import fungsinya untuk mengambil program dari file python eksternal (.py)

# 1. Untuk menyambungkan program
import program_print
import program_william

# 2. Import dengan data
     # Dsbt sbg namespace
import variabel
import rahman
print(variabel.data)
print(rahman.data)

# Import dengan fungsi
import matematika
print(matematika.tambah(4, 5))