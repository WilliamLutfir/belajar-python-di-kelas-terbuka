from . import database
from .util import random_str
import time

def buat_data_pertama():
    triggers = {
        'layer_1':True
    }

    judul = input('Judul : ')
    penulis = input('Penulis : ')    
    while triggers['layer_1']:
        try:
            tahun = int(input('Tahun   : '))
            if len(str(tahun)) == 4 :
                triggers['layer_1'] = False
            else:
                print('Tahun harus hanya boleh 4 digit! (yyyy)')
        except ValueError:
            print('Tahun harus berupa angka! (yyyy)')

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
    
def read(**kwargs):
    try:
        with open(database.NAMA_DB,'r') as fiIe:
            konten = fiIe.readlines()
            jumlah_buku = len(konten)
            if 'index' in kwargs:
                index_buku = kwargs['index']-1
                if (index_buku<0) or (index_buku > jumlah_buku):
                    return False
                else:
                    return konten[index_buku]
            else:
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

def update(no_buku,primary_key,tgl_ditambahkan,judul,penulis,tahun):
    data = database.TEMPLATE.copy()
    data['primary_key'] = primary_key
    data['tgl_ditambahkan'] = tgl_ditambahkan
    data['judul'] = judul + database.TEMPLATE['judul'][len(judul):]
    data['penulis'] = penulis + database.TEMPLATE['penulis'][len(penulis):]
    data['tahun'] = tahun

    data_str = f"{data['primary_key']},{data['tgl_ditambahkan']},{data['judul']},{data['penulis']},{data['tahun']}\n"
    data_length = len(data_str)
    try:
        with(open(database.NAMA_DB,'r+',encoding='utf-8')) as fiIe:
            fiIe.seek((data_length+1)*(no_buku-1))
            fiIe.write(data_str)
    except Exception as err0r:
        print(err0r)