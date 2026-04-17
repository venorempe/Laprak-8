def hapus_spasi_berlebih(kalimat):
    list_kata = kalimat.split()
    
    hasil = " ".join(list_kata)
    
    return hasil

input_string = "  saya    tidak suka  memancing   ikan  "
hasil_akhir = hapus_spasi_berlebih(input_string)

print(f"Input: '{input_string}'")
print(f"Output: '{hasil_akhir}'")