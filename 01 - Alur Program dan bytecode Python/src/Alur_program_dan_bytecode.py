import time
start_time = time.time()
print("Halo")
print("Dunia")
print("Hello World")
a=10
print(10)
"""
Kita bisa mengcompile python ke bytecode
"""
for a in range(1,7):
    for b in range(a):
        print(a, end=" ")
    print("")
print(time.time()-start_time,"detik")