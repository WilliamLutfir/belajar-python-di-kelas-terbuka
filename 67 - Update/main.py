if __name__=='__main__':
    import os
    sistem_operasi = os.name

    import crud

    triggers = {
        'layer_1':True
    }

    match sistem_operasi:
        case 'posix': os.system('clear')
        case 'nt': os.system('cls')
    print('Selamat Datang Di Program')
    print(f"{'Database Perpustakaan':^25}")
    print('-'*25)
    # Cek database ada/tidak
    crud.init_console()

    while(triggers['layer_1']):
        match sistem_operasi:
            case 'posix': os.system('clear')
            case 'nt': os.system('cls')

        print('Selamat Datang Di Program')
        print(f"{'Database Perpustakaan':^25}")
        print('-'*25)
        print('1. Tampilkan semua buku')
        print('2. Tambah buku baru')
        print('3. Ubah data buku')
        print('4. Hapus buku')
        pilihan_pengguna = input('\nMasukkan opsi : ')

        print()
        match pilihan_pengguna:
            case '1': crud.read_console()
            case '2': crud.create_console()
            case '3': crud.update_console()
            case '4': print('Hapus buku')

        is_done = input('Apakah anda sudah selesai? (y/t) : ')
        if (is_done=='y') or (is_done=='Y'):
            triggers['layer_1'] = False

    print('\n\nProgram Berakhir!')

    