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
    print('\n' + ('-'*100))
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
    
def update_console():
    read_console()

    triggers = {
        'layer_1':True
    }
    while(triggers['layer_1']):
        try:
            no_buku = int(input('Pilih nomor buku yang akan diubah : '))            
            data_buku = operasi.read(index=no_buku)
            triggers['layer_1'] = False
        except ValueError:
            print('Nomor buku harus berupa angka!\n')
        except Exception:
            print(Exception)        
        # if data_buku:
        #     triggers['layer_1'] = False
        # else:
        #     print('Nomor buku harus berupa angka!')

    data_break = data_buku.split(',')
    primary_key = data_break[0]
    tgl_ditambahkan = data_break[1]
    judul = data_break[2]
    penulis = data_break[3]
    tahun = data_break[4][:-1]
    
    triggers_2 = {
        'layer_1':True
    }
    while(triggers_2['layer_1']):
        print('\n\n'+'-'*100)
        print('Silahkan pilih data mana yang ingin diubah :')
        print(f'1. Judul   = {judul:.40}')
        print(f'2. Penulis = {penulis:.40}')
        print(f'3. Tahun   = {tahun:4}')
        user_option = input('Pilih data [1,2,3] : ')

        print('\n\n'+'-'*100)
        match user_option:
            case '1': judul = input('Judul : ')
            case '2': penulis = input('Penulis : ')
            case '3':
                triggers_3 = {
                    'layer_1':True
                }
                while triggers_3['layer_1']:
                    try:
                        tahun = int(input('Tahun : '))
                        if len(str(tahun)) == 4 :
                            triggers_3['layer_1'] = False
                        else:
                            print('Tahun harus hanya boleh 4 digit! (yyyy)')
                    except ValueError:
                        print('Tahun harus berupa angka! (yyyy)')
            case _: print('Pilihan hanya boleh [1,2,3]!')

        print('\n\nData baru anda :')
        print(f'1. Judul   = {judul:.40}')
        print(f'2. Penulis = {penulis:.40}')
        print(f'3. Tahun   = {tahun:4}')
        is_done = input('Apakah anda sudah selesai edit data buku? (y/t) : ')
        print()
        if (is_done=='y') or (is_done=='Y'):
            triggers_2['layer_1'] = False

    operasi.update(no_buku,primary_key,tgl_ditambahkan,judul,penulis,tahun)

def delete_console():
    read_console()

    triggers = {
        'layer_1':True
    }
    while(triggers['layer_1']):
        try:
            no_buku = int(input('Pilih nomor buku yang akan dihapus : '))            
            data_buku = operasi.read(index=no_buku)

            data_break = data_buku.split(',')
            primary_key = data_break[0]
            tgl_ditambahkan = data_break[1]
            judul = data_break[2]
            penulis = data_break[3]
            tahun = data_break[4][:-1]
    
            print('\n\n'+'-'*100)
            print('Buku yang ingin anda hapus :')
            print(f'1. Judul   = {judul:.40}')
            print(f'2. Penulis = {penulis:.40}')
            print(f'3. Tahun   = {tahun:4}')
            is_done = input('\nApakah anda yakin ingin hapus buku ini? (y/t) : ')
            print('\n')
            if (is_done=='y') or (is_done=='Y'):
                operasi.delete(no_buku)
                print(f'Buku berjudul {judul.strip()}, berhasil dihapus!\n')

                triggers['layer_1'] = False
        except ValueError:
            print('Nomor buku harus berupa angka!\n')
        except Exception as err0r:
            print(err0r)