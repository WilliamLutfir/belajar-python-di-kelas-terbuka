ulang=True
while ulang:
    print("=== Program Konversi Suhu ===")
    print("1. Celcius    (c)")
    print("2. Reamur     (r)")
    print("3. Fahrenheit (f)")
    print("4. Kelvin     (k)")
    suhuAwal=input("Silahkan masukkan suhu awal : ")
    if suhuAwal=="c" or suhuAwal=="1":
        celcius=float(input("Silahkan masukkan suhu dalam Celcius : "))
        print()
        print("Suhu ",celcius," °C.",sep='')

        reamur=(4/5)*celcius
        print("Suhu dalam Reamur     adalah ",reamur," R°.",sep='')

        fahrenheit=(9/5)*celcius+32
        print("Suhu dalam Fahrenheit adalah ",fahrenheit," °F.",sep='')

        kelvin=celcius+273.15
        print("Suhu dalam Kelvin     adalah ",kelvin," °K.",sep='')
        exit()
    elif suhuAwal=="r" or suhuAwal=="2":
        reamur=float(input("Silahkan masukkan suhu dalam Reamur : "))
        print()
        print("Suhu ",reamur," R°.",sep='')

        celcius=(5/4)*reamur
        print("Suhu dalam Celcius    adalah ",celcius," °C.",sep='')

        fahrenheit=(9/4)*reamur+32
        print("Suhu dalam Fahrenheit adalah ",fahrenheit," °F.",sep='')

        kelvin=(5/4)*reamur+273.15
        print("Suhu dalam Kelvin     adalah ",kelvin," °K.",sep='')
        ulang=False
    elif suhuAwal=="f" or suhuAwal=="3":
        fahrenheit=float(input("Silahkan masukkan suhu dalam Fahrenheit : "))
        print()
        print("Suhu ",fahrenheit," °F.",sep='')

        celcius=(5/9)*(fahrenheit-32)
        print("Suhu dalam Celcius adalah ",celcius," °C.",sep='')

        reamur=(4/9)*(fahrenheit-32)
        print("Suhu dalam Reamur  adalah ",reamur," R°.",sep='')

        kelvin=celcius+273.15
        print("Suhu dalam Kelvin  adalah ",kelvin," °K.",sep='')
        ulang=False
    elif suhuAwal=="k" or suhuAwal=="4":
        kelvin=float(input("Silahkan masukkan suhu dalam Kelvin : "))
        print()
        print("Suhu ",kelvin," °K.",sep='')

        celcius=kelvin-273.15
        print("Suhu dalam Celcius    adalah ",celcius," °C.",sep='')

        reamur=(4/5)*(kelvin-273.15)
        print("Suhu dalam Reamur     adalah ",reamur," R°.",sep='')
        
        fahrenheit=(9/5)*celcius+32
        print("Suhu dalam Fahrenheit adalah ",fahrenheit," °F.",sep='')
        ulang=False
    else :
        ulang2=True
        while ulang2:
            pilihan=input("Maaf, masukan anda tidak valid. Apakah anda ingin mengulang kembali? (Y/T) : ")
            if pilihan=="y" or pilihan=="Y":
                ulang=True
                ulang2=False
            elif pilihan=="t" or pilihan=="T":
                ulang=False
                ulang2=False
