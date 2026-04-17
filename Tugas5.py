import re
from datetime import datetime

def proses_tanggal(teks):
    pola = r'\d{4}-\d{2}-\d{2}'
    tanggal_ditemukan = re.findall(pola, teks)
    
    hari_ini = datetime.today()
    
    print("Hasil:")
    for tgl_str in tanggal_ditemukan:
        tgl_obj = datetime.strptime(tgl_str, '%Y-%m-%d')
        
        selisih = (hari_ini - tgl_obj).days
        
        tgl_format_baru = tgl_obj.strftime('%d-%m-%Y')
        
        print(f"{tgl_format_baru} selisih {selisih} hari")

teks_input = "Pada tanggal 1945-08-17 Indonesia merdeka. Pangeran Diponegoro (TL: 1785-11-11), Pattimura (TL: 1783-06-08) dan Ki Hajar Dewantara (1889-05-02)."

proses_tanggal(teks_input)