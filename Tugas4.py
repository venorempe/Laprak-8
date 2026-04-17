import string

def cari_kata_ekstrim(kalimat):
    translator = str.maketrans('', '', string.punctuation)
    kalimat_bersih = kalimat.translate(translator)
    list_kata = kalimat_bersih.split()

    if not list_kata:
        return None, None

    kata_terpendek = min(list_kata, key=len)
    kata_terpanjang = max(list_kata, key=len)

    return kata_terpendek, kata_terpanjang

kalimat_input = "red snakes and a black frog in the pool"
terpendek, terpanjang = cari_kata_ekstrim(kalimat_input)

print(f"Kalimat: '{kalimat_input}'")
print(f"Terpendek: {terpendek}")
print(f"Terpanjang: {terpanjang}")