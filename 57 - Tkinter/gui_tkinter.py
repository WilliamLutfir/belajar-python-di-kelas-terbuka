import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo

           # Factory/Pembuatannya
jendela = tk.Tk()

jendela.configure(bg='white')
jendela.geometry('300x200')
jendela.resizable(False,False)
jendela.title('Sapa Dia!')

# Variabel milik tkinter
NAMA_DEPAN = tk.StringVar()
NAMA_BELAKANG = tk.StringVar()

# Event tombol
def tombol_klik():
    # print(f'{NAMA_DEPAN.get()} {NAMA_BELAKANG.get()}')
    pesan = f'Halo {NAMA_DEPAN.get()} {NAMA_BELAKANG.get()}!'
    showinfo(title='Apa Kabar!',message=pesan)

# Membuat Framenya
input_frame = ttk.Frame(jendela)
# Penempatan Grid, Pack, Place       # sumbu x
input_frame.pack(padx=10,pady=10,fill='x',expand=True)

# Komponen-komponen
# 1. Label nama depan
nama_depan_label = ttk.Label(input_frame,text='Nama Depan')
                    # padx=10,pady=10,
nama_depan_label.pack(padx=10,fill='x',expand=True)


# 2. Entry nama depan
nama_depan_entry = ttk.Entry(input_frame,textvariable=NAMA_DEPAN)
                    # padx=10,pady=10,
nama_depan_entry.pack(padx=10,fill='x',expand=True)


# 3. Label nama belakang
nama_belakang_label = ttk.Label(input_frame,text='Nama Belakang')
                       # padx=10,pady=10,
nama_belakang_label.pack(padx=10,fill='x',expand=True)


# 4. Entry nama belakang
nama_belakang_entry = ttk.Entry(input_frame,textvariable=NAMA_BELAKANG)
                       # padx=10,pady=10,
nama_belakang_entry.pack(padx=10,fill='x',expand=True)


# 5. Tombol
tombol_sapa = ttk.Button(input_frame,text='Sapa!',command=tombol_klik)
tombol_sapa.pack(padx=10,pady=10,fill='x',expand=True)


      # Membuat agar aplikasi standby loop sampai ditutup
jendela.mainloop()