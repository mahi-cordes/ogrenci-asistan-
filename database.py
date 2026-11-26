import sqlite3

def baglanti_kur():
    veritabani =sqlite3.connect("ogrenciler.db")
    return veritabani


def tablolar_olustur():
    veritabani = baglanti_kur()
    imlec = veritabani.cursor()
    
    imlec.execute("""
            CREATE TABLE IF NOT
EXISTS ogrenciler (
            kimlik INTEGER PRIMARY KEY AUTOINCREMENT,
            isim TEXT NOT NULL,
            soyisim TEXT NOT NULL,
            yas INTEGER,
            ogrenci_numarasi TEXT UNIQUE
        )
    """)

    veritabani.commit()
    veritabani.close()