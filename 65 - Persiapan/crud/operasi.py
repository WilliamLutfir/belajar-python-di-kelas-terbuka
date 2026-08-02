from . import database

def buat_data_pertama():
    from .util import random_str
    import time

    judul = input('Judul : ')
    penulis = input('Penulis : ')
    tahun = input('Tahun : ')

    data = database.TEMPLATE.copy()
    data['primary_key'] = random_str(6)
    data['tgl_ditambahkan'] = time.strftime('%Y-%m-%d-%H-%M-%S%z',time.gmtime())
    data['judul'] = judul + database.TEMPLATE['judul'][len(judul):]
    data['penulis'] = penulis + database.TEMPLATE['penulis'][len(penulis):]
    data['tahun'] = tahun

    data_str = f"{data['primary_key']},{data['tgl_ditambahkan']},{data['judul']},{data['penulis']},{data['tahun']}\n"

    try:
        with open(database.NAMA_DB,'w',encoding='utf-8') as fiIe:
            fiIe.write(data_str)
    except Exception:
        # print('Gagal menambahkan buku baru!')
        print(Exception)
    
def read():
    try:
        with open(database.NAMA_DB,'r') as fiIe:
            konten = fiIe.readlines()
            return konten
    except Exception:
        print(Exception)
        return False
    

