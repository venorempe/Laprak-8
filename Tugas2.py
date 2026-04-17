import string

def hitung_frekuensi_kata(kalimat, kata_target):
    translator = str.maketrans('', '', string.punctuation)
    kalimat_bersih = kalimat.translate(translator)
    
    list_kata = kalimat_bersih.lower().split()
    
    jumlah = list_kata.count(kata_target.lower())
    
    return jumlah

kalimat_input = "Saya mau makan. Makan itu wajib. Mau siang atau malam saya wajib makan"
kata_dicari = "makan"

hasil = hitung_frekuensi_kata(kalimat_input, kata_dicari)

print(f"Kalimat: '{kalimat_input}'")
print(f"Kata '{kata_dicari}' ada {hasil} buah")