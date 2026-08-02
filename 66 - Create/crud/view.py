from . import operasi

def read_console():
    data_file = operasi.read()
    index = 'No'
    judul = 'Judul'
    penulis = 'Penulis'
    tahun = 'Tahun'

    print('\n'+'-'*100)
    print(f'{index:^4} | {judul:^40} | {penulis:^40} | {tahun:^5}')

    print('='*100)
    for i,d in enumerate(data_file):
        data_break = d.split(',')
        primary_key = data_break[0]
        tgl_ditambahkan = data_break[1]
        judul = data_break[2]
        penulis = data_break[3]
        tahun = data_break[4]

        print(f'{i+1:^4} | {judul:.40} | {penulis:.40} | {tahun:4}',end='')
    print( ('-'*100)+'\n' )

def create_console():
    print('\n\n' + ('-'*100))
    print('Silahkan tambah buku baru\n')
    judul = input('Judul   : ')
    penulis = input('Penulis : ')

    triggers = {
        'layer_1':True
    }
    while triggers['layer_1']:
        try:
            tahun = int(input('Tahun   : '))
            if len(str(tahun)) == 4 :
                triggers['layer_1'] = False
            else:
                print('Tahun harus hanya boleh 4 digit! (yyyy)')
        except ValueError:
            print('Tahun harus berupa angka! (yyyy)')

    operasi.create(judul,penulis,tahun)
    print('\n\nBerikut adalah buku yang baru saja ditambahkan :')
    read_console()
    
