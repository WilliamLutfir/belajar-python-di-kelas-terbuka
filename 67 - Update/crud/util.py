def random_str(panjang:int)->int:
    import random
    import string

    hasil_random = ''.join( random.choice(string.ascii_letters) for i in range(panjang) )

    return hasil_random