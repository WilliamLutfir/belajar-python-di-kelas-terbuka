import os
os.system('cls')

import pygame

isRun = True
# Obejek game
# Posisi
posisi_x = 250
posisi_y = 250
# Ukuran
panjang = 20
lebar = 20
# Kecepatan gerak
kecepatan = 10

# Melakukan inisialisasi Pygame
pygame.init()

# Membuat display surface object
jendela_lebar = 500
jendela_panjang = 500
jendela = pygame.display.set_mode((jendela_lebar,jendela_panjang))

while isRun:
                    # delay selama mili detik
    pygame.time.delay(10)

    # Mengambil user input atau database input
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            isRun = False

    # Ambil semua keyboard press event
    kunci = pygame.key.get_pressed()
    # Ambil ke kiri
    if kunci[pygame.K_LEFT] and (posisi_x > 0):
        posisi_x -= kecepatan
    if kunci[pygame.K_RIGHT] and (posisi_x < (jendela_lebar-lebar) ):
        posisi_x += kecepatan
    if kunci[pygame.K_DOWN] and (posisi_y < (jendela_panjang-panjang) ):
        posisi_y += kecepatan
    if kunci[pygame.K_UP] and (posisi_y > 0):
        posisi_y -= kecepatan
    
    # game dynamic
    
    # Update aset
                # rgb
    jendela.fill((255,255,255))
                            # rgb
    pygame.draw.rect(jendela,(255,0,0),(posisi_x,posisi_y,panjang,lebar))
    # Render ke display
    pygame.display.update()

pygame.quit()