import os
os.system('cls')

import numpy as np

list_a = [1,2,3,4]
vektor_a = np.array([1,2,3,4])
print(list_a)
print(f'list_a = {list_a}')
print(vektor_a)
print(f'vektor_a = {vektor_a}')
print(f'vektor_a^2 = {vektor_a**2}')
print(f'vektor_a * 5 = {vektor_a*5}\n')

matriks_b = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])
print(f'matriks_b =\n{matriks_b}')
print(f'matriks_b^2 =\n{matriks_b**2}')
zeros_c = np.zeros((2,2))
print(f'zeros_c =\n{zeros_c}')
ones_d = np.ones((3,3))
print(f'ones_d =\n{ones_d}\n')

jumlah = matriks_b + matriks_b**2 + ones_d
print(f'jumlah =\n{jumlah}')