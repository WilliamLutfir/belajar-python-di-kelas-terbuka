from . import database
from .util import random_str
import time

def buat_data_pertama():
    triggers = {
        'layer_1':True
    }

    judul = input('Judul : ')
    penulis = input('Penulis : ')
    tahun = input('Tahun : ')

    data = database.TEMPLATE.copy()
    data['primary_key'] = random_str(6)
    data['tgl_ditambahkan'] = time.strftime('%Y-%m-%d-%H-%M-%S%z',time.gmtime())
    data['judul'] = judul + database.TEMPLATE['judul'][len(judul):]
    data['penulis'] = penulis + database.TEMPLATE['penulis'][len(penulis):]
    while triggers['layer_1']:
        try:
            tahun = int(input('Tahun   : '))
            if len(str(tahun)) == 4 :
                triggers['layer_1'] = False
            else:
                print('Tahun harus hanya boleh 4 digit! (yyyy)')
        except ValueError:
            print('Tahun harus berupa angka! (yyyy)')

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
    
def create(judul,penulis,tahun):
    data = database.TEMPLATE.copy()
    data['primary_key'] = random_str(6)
    data['tgl_ditambahkan'] = time.strftime('%Y-%m-%d-%H-%M-%S%z',time.gmtime())
    data['judul'] = judul + database.TEMPLATE['judul'][len(judul):]
    data['penulis'] = penulis + database.TEMPLATE['penulis'][len(penulis):]
    data['tahun'] = tahun

    data_str = f"{data['primary_key']},{data['tgl_ditambahkan']},{data['judul']},{data['penulis']},{data['tahun']}\n"
    try:
        with open(database.NAMA_DB,'a',encoding='utf-8') as fiIe:
            fiIe.write(data_str)
    except Exception:
        # print('Gagal menambahkan buku baru!')
        print(Exception)