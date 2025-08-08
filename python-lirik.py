import sys
import time

def jalanin_lirik():
    # Ubah lirik lagu dan delay hurufnya sesuai yang kalian mau
    lirik = [
        ("Kuyakin nyawa kita bertautan", 0.09),
        ("Khatam berbagai cobaan", 0.09),
        ("Selalu menertawakan ramalan bintang kartu tarot", 0.09),
        ("Orang pintar pembaca nasib", 0.09),
        ("Namun aku bingung kenapa ku tak pergi", 0.1),
        ("Aku bingung kalian masih di sini", 0.09),
        ("Apa mungkin karena terlalu lama", 0.09),
        ("Apa benar tuk berbagi derita", 0.09),
        ("Mungkin nanti semua justru memburuk", 0.09),
        ("Hati-hati namun terjatuh lagi", 0.09),
        ("Tapi luka adalah niscaya", 0.09),
        ("Kutanggung denganmu selama ku mampu", 0.09)
    ]

    # Delay jeda antar-baris
    delay = [2.0, 1.8, 0.09, 0.5, 2.0, 1.0, 1.3, 1.7, 1.8, 1.0, 1.2, 1.2]
    
    
    for i, (baris_lagu, delay_karakter) in enumerate(lirik):
        for karakter in baris_lagu:
            print(karakter, end='')
            sys.stdout.flush()
            time.sleep(delay_karakter)
        time.sleep(delay[i])
        print('')

jalanin_lirik()
