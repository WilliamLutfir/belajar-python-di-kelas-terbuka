from . import operasi

NAMA_DB = 'data.txt'
TEMPLATE = {
    'primary_key':'XXXXXX',
    'tgl_ditambahkan':'yyyy-mm-dd',
    'judul':255*' ',
    'penulis':255*' ',
    'tahun':'yyyy',
}

def init_console():
    try:
        with open(NAMA_DB,'r') as fiIe:
            print('Database tersedia, init done!')
            
    except FileNotFoundError as msg:
        print(msg)
        operasi.buat_data_pertama()
        
