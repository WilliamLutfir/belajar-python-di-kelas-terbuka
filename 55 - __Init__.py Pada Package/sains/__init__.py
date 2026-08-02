# __init__.py__ akan mengeksekusi kode yang ada di dalamnya ketika package diimport.

# print('Halo dari sains!')

# Tanda titik (.) ini Ini menginstruksikan Python untuk mencari dan mengambil modul bernama matematika dari folder atau package yang sama persis dengan tempat file __init__.py ini berada, alih-alih mencarinya secara global.
# Satu titik (.): Folder atau package saat ini.
# Dua titik (..): Folder atau package satu tingkat di atasnya (parent directory).
# file __init__.py__ ini untuk mendaftarkan modul-modul yang ada di dalam package sains agar dapat diakses ketika package sains diimport. Dengan adanya file __init__.py__, kita dapat mengimpor modul-modul tersebut dengan cara yang lebih terstruktur dan rapi.

from . import matematik4
from . import fisika
from .matematik4 import kali

from . import matematika

__all__ = ['matematika','fisika']