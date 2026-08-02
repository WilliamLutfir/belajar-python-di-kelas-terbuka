def read_console():
    from . import operasi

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