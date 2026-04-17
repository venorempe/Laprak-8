import re
import random
import string

def generate_password(panjang=8):
    karakter = string.ascii_letters + string.digits
    return ''.join(random.choice(karakter) for i in range(panjang))

def proses_email(teks):
    pola_email = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    emails = re.findall(pola_email, teks)
    
    print("Hasil:")
    for email in emails:
        username = email.split('@')[0]
        
        password = generate_password(8)
        
        print(f"{email} username: {username} , password: {password}")

teks_input = """
anton@mail.com dimiliki oleh antonius
budi@gmail.co.id dimiliki oleh budi anwari
slamet@getnada.com dimiliki oleh slamet slumut
matahari@tokopedia.com dimiliki oleh toko matahari
"""

proses_email(teks_input)