def cek_anagram(kata1, kata2):
    
    kata1 = kata1.lower().replace(" ", "")
    kata2 = kata2.lower().replace(" ", "")

    if len(kata1) != len(kata2):
        return False

    return sorted(kata1) == sorted(kata2)

input1 = input("Masukkan kata pertama: ")
input2 = input("Masukkan kata kedua: ")

if cek_anagram(input1, input2):
    print(f"'{input1}' dan '{input2}' adalah ANAGRAM.")
else:
    print(f"'{input1}' dan '{input2}' BUKAN anagram.")