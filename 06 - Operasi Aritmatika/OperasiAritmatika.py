print("=== Operasi Aritmatika ===")
print("(Operasi Tambah)")
a=10
b=3
print(a,"+",b," = ",a+b,sep="")
print()

print("(Operasi Kurang)")
print(a,"-",b," = ",a-b,sep="")
print()

print("(Operasi Kali)")
print(a,"x",b," = ",a*b,sep="")
print()

print("(Operasi Bagi)")
print(a,"/",b," = ",a/b,sep="")
print()

print("(Operasi Eksponen/Pangkat)")
print(a,"^",b," = ",a**b,sep="")
print()

print("(Operasi Modulus)")
print(a,"%",b," = ",a%b,sep="")
print()

print("(Operasi Floor Division)")
print(a,"/",b," = ",a/b,sep="")
print(a,"//",b," = ",a//b,sep="")
print()

print("=== Urutan Eksekusi Operasi Aritmatika (Operational Precedence) ===")
print("() → eksponen → KaliBagiMod → TambahKurang")
print()

x=3
y=2
z=4
hasil=x**y*z+x/y-y%z//x
print("(",x,"**",y,"*",z,")","+","(",x,"/",y,")","-","(",y,"%",z,"//",x,")"," = ",hasil,sep="")
hasil=x+y*z
print(x,"+",y,"*",z," = ",hasil,sep="")
hasil=(x+y)*z
print("(",x,"+",y,")","*",z," = ",hasil,sep="")
