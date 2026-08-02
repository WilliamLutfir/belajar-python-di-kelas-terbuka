print("=== Casting Tipe Data ===")
# Casting adalah penuangan nilai ke tipe data lain.
print("(Integer Ke ...)")
dataInt=9
print("dataInt = ",dataInt," | Bertipe : ",type(dataInt))
dataFloat=float(dataInt)
print("dataFloat = ",dataFloat," | Bertipe : ",type(dataFloat))
dataStr=str(dataInt)
print("dataStr = ",dataStr," | Bertipe : ",type(dataStr))
dataBool=bool(dataInt)
print("dataBool = ",dataBool," | Bertipe : ",type(dataBool))
dataBool=bool(0) # false -> 0 | "" | kosong
                 # angka diluar nol akan menghasilkan 'true'
print("dataBool = ",dataBool," | Bertipe : ",type(dataBool))
print()

print("(Float Ke ...)")
dataFloat=9.9
print("dataFloat = ",dataFloat," | Bertipe : ",type(dataFloat))
dataInt=int(dataFloat) # Akan dibulatkan ke bawah
print("dataInt = ",dataInt," | Bertipe : ",type(dataInt))
dataStr=str(dataFloat)
print("dataStr = ",dataStr," | Bertipe : ",type(dataStr))
dataBool=bool(dataFloat)
print("dataBool = ",dataBool," | Bertipe : ",type(dataBool))
dataBool=bool(0) # false -> 0 | "" | kosong
                 # angka diluar nol akan menghasilkan 'true'
print("dataBool = ",dataBool," | Bertipe : ",type(dataBool))
print()

print("(Boolean Ke ...)")
dataBool=bool(0) # false -> 0 | "" | kosong
                 # angka diluar nol akan menghasilkan 'true'
print("dataBool = ",dataBool," | Bertipe : ",type(dataBool))
dataBool2=True
print("dataBool2 = ",dataBool2," | Bertipe : ",type(dataBool2))
dataFloat=float(dataBool)
print("dataFloat = ",dataFloat," | Bertipe : ",type(dataFloat))
dataFloat=float(dataBool2)
print("dataFloat = ",dataFloat," | Bertipe : ",type(dataFloat))
dataInt=int(dataBool) # Akan dibulatkan ke bawah
print("dataInt = ",dataInt," | Bertipe : ",type(dataInt))
dataInt=int(dataBool2) # Akan dibulatkan ke bawah
print("dataInt = ",dataInt," | Bertipe : ",type(dataInt))
dataStr=str(dataBool)
print("dataStr = ",dataStr," | Bertipe : ",type(dataStr))
dataStr=str(dataBool2)
print("dataStr = ",dataStr," | Bertipe : ",type(dataStr))
print()

print("(String Ke ...)")
dataStr="10"
print("dataStr = ",dataStr," | Bertipe : ",type(dataStr))
dataInt=int(dataStr) # Harus string angka
print("dataInt = ",dataInt," | Bertipe : ",type(dataInt))
dataFloat=float(dataStr) # Harus string angka
print("dataFloat = ",dataFloat," | Bertipe : ",type(dataFloat))
dataBool=bool(dataStr)
print("dataBool = ",dataBool," | Bertipe : ",type(dataBool))
dataBool=bool(0) # false -> 0 | "" | kosong
                 # angka diluar nol akan menghasilkan 'true'
print("dataBool = ",dataBool," | Bertipe : ",type(dataBool))
print()