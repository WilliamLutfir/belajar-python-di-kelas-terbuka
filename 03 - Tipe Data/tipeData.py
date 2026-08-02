print("=== Tipe Data Angka Satuan (Integer) ===")
dataInteger=1
print("Data Integer : ",dataInteger," | Bertipe : ",type(dataInteger))
print()

print("=== Tipe Data Angka Pecahan (Float) ===")
dataFloat=1.5
print("Data Float : ",dataFloat," | Bertipe : ",type(dataFloat))
print()

print("=== Tipe Data String/Kumpulan Karakter (String) ===")
dataString="William26"
print("Data String : ",dataString," | Bertipe : ",type(dataString))
print()

print("=== Tipe Data Boolean/Biner (Boolean) ===")
dataBoolean=True
print("Data Boolean : ",dataBoolean," | Bertipe : ",type(dataBoolean))
print()

print("=== Tipe Data Khusus ===")
print("(Bilangan Kompleks)")
dataKompleks=complex(5,6)
print("Data Kompleks : ",dataKompleks," | Bertipe : ",type(dataKompleks))
print()

print("(Tipe Data Dari Bahasa C)")
from ctypes import c_double,c_char,c_long
dataCdouble=c_double(10.5)
print("Data C Double : ",dataCdouble," | Bertipe : ",type(dataCdouble))
print()