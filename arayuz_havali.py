# Öğrenci Asistanı - Görsel Arayüz
# Mevcut main.py ve database.py dosyalarını değiştirmez.
# Bu dosyayı aynı klasöre koyup arayuz.py olarak çalıştırın.

import tkinter as tk
from tkinter import ttk, messagebox
from database import baglanti_kur, tablolar_olustur

ARKA_PLAN = "#0B1020"
BEYAZ = "#151D32"
PEMBE = "#8B5CF6"
PEMBE_KOYU = "#6D28D9"
LILA = "#25304A"
YAZI = "#F3F4F6"
IKINCIL = "#A8B3C7"


class OgrenciAsistani:
    def __init__(self, pencere):
        self.pencere = pencere
        self.pencere.title("Öğrenci Asistanı")
        self.pencere.geometry("1120x740")
        self.pencere.minsize(850, 600)
        self.pencere.configure(bg=ARKA_PLAN)

        self.stil_ayarla()
        self.arayuzu_olustur()
        self.ogrencileri_goster()

    def stil_ayarla(self):
        stil = ttk.Style()
        stil.theme_use("clam")
        stil.configure(
            "Treeview", background=BEYAZ, foreground=YAZI,
            fieldbackground=BEYAZ, rowheight=34,
            font=("Segoe UI", 10)
        )
        stil.configure(
            "Treeview.Heading", background=LILA, foreground=YAZI,
            font=("Segoe UI", 10, "bold"), padding=9
        )
        stil.map(
            "Treeview",
            background=[("selected", "#34466B")],
            foreground=[("selected", YAZI)]
        )

    def arayuzu_olustur(self):
        ust = tk.Frame(self.pencere, bg=ARKA_PLAN)
        ust.pack(fill="x", padx=30, pady=(24, 12))

        tk.Label(
            ust, text="🎓 Öğrenci Asistanı",
            font=("Segoe UI", 25, "bold"), bg=ARKA_PLAN, fg=YAZI
        ).pack(anchor="w")
        tk.Label(
            ust, text="Öğrenci kayıtlarını kolayca yönet",
            font=("Segoe UI", 11), bg=ARKA_PLAN, fg=IKINCIL
        ).pack(anchor="w", pady=(4, 0))

        kartlar = tk.Frame(self.pencere, bg=ARKA_PLAN)
        kartlar.pack(fill="x", padx=30, pady=10)
        self.toplam_yazi = self.bilgi_karti(kartlar, "👩‍🎓  Toplam öğrenci", "0")
        self.kayit_yazi = self.bilgi_karti(kartlar, "💾  Kayıt sistemi", "Aktif")

        govde = tk.Frame(self.pencere, bg=ARKA_PLAN)
        govde.pack(fill="both", expand=True, padx=30, pady=12)

        sol = tk.Frame(
            govde, bg=BEYAZ, highlightbackground="#33415F",
            highlightthickness=1
        )
        sol.pack(side="left", fill="y", padx=(0, 15))

        tk.Label(
            sol, text="✨ Yeni Öğrenci Ekle",
            font=("Segoe UI", 15, "bold"), bg=BEYAZ, fg=YAZI
        ).pack(anchor="w", padx=20, pady=(20, 15))

        self.isim_giris = self.giris_alani(sol, "Ad")
        self.soyisim_giris = self.giris_alani(sol, "Soyad")
        self.yas_giris = self.giris_alani(sol, "Yaş")
        self.numara_giris = self.giris_alani(sol, "Öğrenci numarası")

        tk.Button(
            sol, text="＋  Öğrenciyi Kaydet", command=self.ogrenci_ekle,
            bg=PEMBE, fg="white", activebackground=PEMBE_KOYU,
            activeforeground="white", relief="flat", bd=0,
            cursor="hand2", font=("Segoe UI", 10, "bold"),
            padx=15, pady=11
        ).pack(fill="x", padx=20, pady=(15, 8))

        tk.Button(
            sol, text="Alanları Temizle", command=self.alanlari_temizle,
            bg=LILA, fg=YAZI, activebackground="#38496B",
            relief="flat", bd=0, cursor="hand2",
            font=("Segoe UI", 10), padx=15, pady=9
        ).pack(fill="x", padx=20, pady=(0, 20))

        sag = tk.Frame(
            govde, bg=BEYAZ, highlightbackground="#33415F",
            highlightthickness=1
        )
        sag.pack(side="left", fill="both", expand=True)

        baslik = tk.Frame(sag, bg=BEYAZ)
        baslik.pack(fill="x", padx=18, pady=(18, 10))
        tk.Label(
            baslik, text="📋 Öğrenci Listesi",
            font=("Segoe UI", 15, "bold"), bg=BEYAZ, fg=YAZI
        ).pack(side="left")

        self.arama_giris = tk.Entry(
            baslik, font=("Segoe UI", 10), relief="solid", bd=1, width=23
        )
        self.arama_giris.pack(side="right", ipady=6)
        self.arama_giris.insert(0, "İsim veya numara ara...")
        self.arama_giris.bind("<FocusIn>", self.arama_yazisini_temizle)
        self.arama_giris.bind("<KeyRelease>", self.ogrencileri_goster)

        tablo_alani = tk.Frame(sag, bg=BEYAZ)
        tablo_alani.pack(fill="both", expand=True, padx=18, pady=(0, 18))

        sutunlar = ("kimlik", "isim", "soyisim", "yas", "numara")
        self.tablo = ttk.Treeview(tablo_alani, columns=sutunlar, show="headings")
        basliklar = {
            "kimlik": ("ID", 50), "isim": ("Ad", 115),
            "soyisim": ("Soyad", 115), "yas": ("Yaş", 55),
            "numara": ("Öğrenci No", 130)
        }
        for sutun, (ad, genislik) in basliklar.items():
            self.tablo.heading(sutun, text=ad)
            self.tablo.column(sutun, width=genislik, anchor="center")

        kaydirma = ttk.Scrollbar(
            tablo_alani, orient="vertical", command=self.tablo.yview
        )
        self.tablo.configure(yscrollcommand=kaydirma.set)
        self.tablo.pack(side="left", fill="both", expand=True)
        kaydirma.pack(side="right", fill="y")

        tk.Label(
            self.pencere,
            text="💗 Eğitim teknolojileri için küçük bir adım",
            font=("Segoe UI", 10, "italic"),
            bg=ARKA_PLAN, fg="#67E8F9"
        ).pack(pady=(0, 15))

    def bilgi_karti(self, ana_kutu, baslik, deger):
        kart = tk.Frame(
            ana_kutu, bg=BEYAZ,
            highlightbackground="#33415F", highlightthickness=1
        )
        kart.pack(side="left", fill="x", expand=True, padx=(0, 12), ipady=10)
        tk.Label(
            kart, text=baslik, font=("Segoe UI", 10),
            bg=BEYAZ, fg=IKINCIL
        ).pack(anchor="w", padx=16, pady=(8, 2))
        yazi = tk.Label(
            kart, text=deger, font=("Segoe UI", 17, "bold"),
            bg=BEYAZ, fg=YAZI
        )
        yazi.pack(anchor="w", padx=16, pady=(0, 7))
        return yazi

    def giris_alani(self, ana_kutu, etiket):
        alan = tk.Frame(ana_kutu, bg=BEYAZ)
        alan.pack(fill="x", padx=20, pady=6)
        tk.Label(
            alan, text=etiket, font=("Segoe UI", 10, "bold"),
            bg=BEYAZ, fg=YAZI
        ).pack(anchor="w", pady=(0, 5))
        giris = tk.Entry(
            alan, font=("Segoe UI", 10), relief="solid", bd=1, width=27
        )
        giris.pack(fill="x", ipady=8)
        return giris

    def arama_yazisini_temizle(self, _olay):
        if self.arama_giris.get() == "İsim veya numara ara...":
            self.arama_giris.delete(0, tk.END)

    def alanlari_temizle(self):
        for alan in (
            self.isim_giris, self.soyisim_giris,
            self.yas_giris, self.numara_giris
        ):
            alan.delete(0, tk.END)

    def ogrenci_ekle(self):
        isim = self.isim_giris.get().strip()
        soyisim = self.soyisim_giris.get().strip()
        yas_metni = self.yas_giris.get().strip()
        numara = self.numara_giris.get().strip()

        if not all((isim, soyisim, yas_metni, numara)):
            messagebox.showwarning("Eksik bilgi", "Lütfen bütün alanları doldur.")
            return

        try:
            yas = int(yas_metni)
            if not 1 <= yas <= 120:
                raise ValueError
        except ValueError:
            messagebox.showwarning(
                "Geçersiz yaş", "Yaş alanına 1 ile 120 arasında bir sayı yaz."
            )
            return

        veritabani = baglanti_kur()
        try:
            imlec = veritabani.cursor()
            imlec.execute(
                """
                INSERT INTO ogrenciler
                (isim, soyisim, yas, ogrenci_numarasi)
                VALUES (?, ?, ?, ?)
                """,
                (isim, soyisim, yas, numara)
            )
            veritabani.commit()
            messagebox.showinfo("Başarılı", "Öğrenci başarıyla kaydedildi! 💗")
            self.alanlari_temizle()
            self.ogrencileri_goster()
        except Exception as hata:
            messagebox.showerror("Kayıt hatası", f"Kayıt yapılamadı:\n{hata}")
        finally:
            veritabani.close()

    def ogrencileri_goster(self, _olay=None):
        for satir in self.tablo.get_children():
            self.tablo.delete(satir)

        arama = self.arama_giris.get().strip()
        if arama == "İsim veya numara ara...":
            arama = ""

        veritabani = baglanti_kur()
        try:
            imlec = veritabani.cursor()
            imlec.execute(
                """
                SELECT kimlik, isim, soyisim, yas, ogrenci_numarasi
                FROM ogrenciler
                WHERE isim LIKE ? OR soyisim LIKE ? OR ogrenci_numarasi LIKE ?
                ORDER BY kimlik DESC
                """,
                (f"%{arama}%", f"%{arama}%", f"%{arama}%")
            )
            for ogrenci in imlec.fetchall():
                self.tablo.insert("", "end", values=ogrenci)

            imlec.execute("SELECT COUNT(*) FROM ogrenciler")
            self.toplam_yazi.config(text=str(imlec.fetchone()[0]))
        except Exception as hata:
            messagebox.showerror(
                "Veritabanı hatası", f"Öğrenciler yüklenemedi:\n{hata}"
            )
        finally:
            veritabani.close()


if __name__ == "__main__":
    tablolar_olustur()
    pencere = tk.Tk()
    uygulama = OgrenciAsistani(pencere)
    pencere.mainloop()
