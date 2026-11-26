

from database import tablolar_olustur, baglanti_kur
tablolar_olustur()

def ogrenci_ekle():

    print("\n===== OGRENCI KAYIT=====")

    isim = input("Ogrencinin adi: ")
    soyisim = input("Ogrencinin soyadi: ")
    yas = int(input("Ogrencinin yasi: "))
    numara = input("Ogrencinin numarasi: ")

    veritabani = baglanti_kur()
    imlec = veritabani.cursor()

    try:
        imlec.execute("""
            INSERT INTO
ogrenciler
            (isim, soyisim, yas, ogrenci_numarasi)
            VALUES (?, ?, ?, ?)
        """, (isim, soyisim, yas, numara))

        veritabani.commit()
        print("Ogrenci basariyarla kaydedildi!")

    except Exception as hata:
        print("kayit hatasi:", hata)

    finally:
        veritabani.close()


def ogrenciler_listele():

    veritabani = baglanti_kur()
    imlec = veritabani.cursor()

    imlec.execute ("SELECT * FROM  ogrenciler")
    ogrenciler = imlec.fetchall()

    print(r"\=== OGRANCI LISTESI ===*")

    for ogrenci in ogrenciler:
        print(ogrenci)

    veritabani.close()

def ana_menu():

       while True:
            print("===== MAHI ONGERNCI SISTEMI =====")
            print("1 - Ogrenci ekle")
            print("2 - Ogrenci listele")
            print("0 - Programdan cik")

            secim = input("Seciminiz: ")

            if secim == "1":
                ogrenci_ekle()

            elif secim == "2":
                ogrenciler_listele()

            elif secim == "0":
                break

            else:
                print("hatali secim yazdiniz")
    
if __name__ == "__main__":
    ana_menu()