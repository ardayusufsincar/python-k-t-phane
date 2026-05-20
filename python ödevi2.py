from abc import ABC, abstractmethod


class Menu:
    @staticmethod
    def goster():
        print("\n===== KUTUPHANE YONETIM SISTEMI =====")
        print("1. Kitap Ekle")
        print("2. Kitap Sil")
        print("3. Kitap Guncelle")
        print("4. Kitaplari Listele")
        print("5. Dergi Ekle")
        print("6. Dergi Sil")
        print("7. Dergi Guncelle")
        print("8. Dergileri Listele")
        print("9. Cikis")



class Kaynak(ABC):

    def __init__(self, ad, yazar):
        self.ad = ad
        self.yazar = yazar

    @property
    def ad(self):
        return self._ad

    @ad.setter
    def ad(self, value):
        self._ad = value

    @property
    def yazar(self):
        return self._yazar

    @yazar.setter
    def yazar(self, value):
        self._yazar = value

class Kitap(Kaynak):

    def __init__(self, ad, yazar, sayfa_sayisi, tur,
                 isbn, yayin_evi, basim_yili, dil,
                 cilt_tipi, baski_sayisi, odunc_durumu):  # Yeni özellikler eklendi

        super().__init__(ad, yazar)

        self.sayfa_sayisi = sayfa_sayisi
        self.tur = tur
        self.isbn = isbn
        self.yayin_evi = yayin_evi
        self.basim_yili = basim_yili
        self.dil = dil
        
       
        self.cilt_tipi = cilt_tipi
        self.baski_sayisi = baski_sayisi
        self.odunc_durumu = odunc_durumu

    @property
    def sayfa_sayisi(self):
        return self._sayfa_sayisi

    @sayfa_sayisi.setter
    def sayfa_sayisi(self, value):
        self._sayfa_sayisi = value

    @property
    def tur(self):
        return self._tur

    @tur.setter
    def tur(self, value):
        self._tur = value


    @property
    def cilt_tipi(self):
        return self._cilt_tipi

    @cilt_tipi.setter
    def cilt_tipi(self, value):
        self._cilt_tipi = value

    @property
    def baski_sayisi(self):
        return self._baski_sayisi

    @baski_sayisi.setter
    def baski_sayisi(self, value):
        self._baski_sayisi = value

    @property
    def odunc_durumu(self):
        return self._odunc_durumu

    @odunc_durumu.setter
    def odunc_durumu(self, value):
        self._odunc_durumu = value


class Dergi(Kaynak):

    def __init__(self, ad, yazar, sayi_no, kategori,
                 yayin_ayi, fiyat, editor, issn,
                 periyot, ek_var_mi, stok_adedi):  # Yeni özellikler eklendi

        super().__init__(ad, yazar)

        self.sayi_no = sayi_no
        self.kategori = kategori
        self.yayin_ayi = yayin_ayi
        self.fiyat = fiyat
        self.editor = editor
        self.issn = issn
        
        
        self.periyot = periyot
        self.ek_var_mi = ek_var_mi
        self.stok_adedi = stok_adedi

    @property
    def sayi_no(self):
        return self._sayi_no

    @sayi_no.setter
    def sayi_no(self, value):
        self._sayi_no = value

    @property
    def kategori(self):
        return self._kategori

    @kategori.setter
    def kategori(self, value):
        self._kategori = value


    @property
    def periyot(self):
        return self._periyot

    @periyot.setter
    def periyot(self, value):
        self._periyot = value

    @property
    def ek_var_mi(self):
        return self._ek_var_mi

    @ek_var_mi.setter
    def ek_var_mi(self, value):
        self._ek_var_mi = value

    @property
    def stok_adedi(self):
        return self._stok_adedi

    @stok_adedi.setter
    def stok_adedi(self, value):
        self._stok_adedi = value


class Islem(ABC):

    @abstractmethod
    def ekle(self):
        pass

    @abstractmethod
    def sil(self):
        pass

    @abstractmethod
    def guncelle(self):
        pass

    @abstractmethod
    def listele(self):
        pass



class KitapIslem(Islem):

    kitaplar = []

    def ekle(self):

        ad = input("Kitap adi: ")
        yazar = input("Yazar: ")
        sayfa_sayisi = input("Sayfa sayisi: ")
        tur = input("Tur: ")
        isbn = input("ISBN No: ")
        yayin_evi = input("Yayin evi: ")
        basim_yili = input("Basim yili: ")
        dil = input("Dil: ")
        
       
        cilt_tipi = input("Cilt Tipi (Karton/Ciltli): ")
        baski_sayisi = input("Baski Sayisi: ")
        odunc_durumu = input("Odunc Durumu (Kutuphanede/Odunc Verildi): ")

        kitap = Kitap(
            ad, yazar, sayfa_sayisi, tur, isbn, yayin_evi, basim_yili, dil,
            cilt_tipi, baski_sayisi, odunc_durumu
        )

        self.kitaplar.append(kitap)
        print("Kitap eklendi.")

    def sil(self):

        ad = input("Silinecek kitap adi: ")

        for kitap in self.kitaplar:
            if kitap.ad == ad:
                self.kitaplar.remove(kitap)
                print("Kitap silindi.")
                return

        print("Kitap bulunamadi.")

    def guncelle(self):

        ad = input("Guncellenecek kitap adi: ")

        for kitap in self.kitaplar:
            if kitap.ad == ad:

                kitap.ad = input("Yeni kitap adi: ")
                kitap.yazar = input("Yeni yazar: ")
                kitap.sayfa_sayisi = input("Yeni sayfa sayisi: ")
                kitap.tur = input("Yeni tur: ")
                kitap.isbn = input("Yeni ISBN: ")
                kitap.yayin_evi = input("Yeni yayin evi: ")
                kitap.basim_yili = input("Yeni basim yili: ")
                kitap.dil = input("Yeni dil: ")
                
               
                kitap.cilt_tipi = input("Yeni Cilt Tipi: ")
                kitap.baski_sayisi = input("Yeni Baski Sayisi: ")
                kitap.odunc_durumu = input("Yeni Odunc Durumu: ")

                print("Kitap guncellendi.")
                return

        print("Kitap bulunamadi.")

    def listele(self):

        if len(self.kitaplar) == 0:
            print("Kayitli kitap yok.")
            return

        print("\n--- KITAP LISTESI ---")

        for kitap in self.kitaplar:
            print(
                f"Ad: {kitap.ad} | "
                f"Yazar: {kitap.yazar} | "
                f"Sayfa: {kitap.sayfa_sayisi} | "
                f"Tur: {kitap.tur} | "
                f"ISBN: {kitap.isbn} | "
                f"Yayin Evi: {kitap.yayin_evi} | "
                f"Basim Yili: {kitap.basim_yili} | "
                f"Dil: {kitap.dil} | "
                f"Cilt Tipi: {kitap.cilt_tipi} | "
                f"Baski Sayisi: {kitap.baski_sayisi} | "
                f"Odunc Durumu: {kitap.odunc_durumu}"
            )



class DergiIslem(Islem):

    dergiler = []

    def ekle(self):

        ad = input("Dergi adi: ")
        yazar = input("Editor/Yazar: ")
        sayi_no = input("Sayi No: ")
        kategori = input("Kategori: ")
        yayin_ayi = input("Yayin ayi: ")
        fiyat = input("Fiyat: ")
        editor = input("Editor: ")
        issn = input("ISSN No: ")
        
       
        periyot = input("Yayin Periyodu (Aylik/Haftalik): ")
        ek_var_mi = input("Ek/Hediye Var mi? (Evet/Hayir): ")
        stok_adedi = input("Stok Adedi: ")

        dergi = Dergi(
            ad, yazar, sayi_no, kategori, yayin_ayi, fiyat, editor, issn,
            periyot, ek_var_mi, stok_adedi
        )

        self.dergiler.append(dergi)
        print("Dergi eklendi.")

    def sil(self):

        ad = input("Silinecek dergi adi: ")

        for dergi in self.dergiler:
            if dergi.ad == ad:
                self.dergiler.remove(dergi)
                print("Dergi silindi.")
                return

        print("Dergi bulunamadi.")

    def guncelle(self):

        ad = input("Guncellenecek dergi adi: ")

        for dergi in self.dergiler:
            if dergi.ad == ad:

                dergi.ad = input("Yeni dergi adi: ")
                dergi.yazar = input("Yeni editor/yazar: ")
                dergi.sayi_no = input("Yeni sayi no: ")
                dergi.kategori = input("Yeni kategori: ")
                dergi.yayin_ayi = input("Yeni yayin ayi: ")
                dergi.fiyat = input("Yeni fiyat: ")
                dergi.editor = input("Yeni editor: ")
                dergi.issn = input("Yeni ISSN: ")
                
              
                dergi.periyot = input("Yeni Yayin Periyodu: ")
                dergi.ek_var_mi = input("Yeni Ek/Hediye Durumu: ")
                dergi.stok_adedi = input("Yeni Stok Adedi: ")

                print("Dergi guncellendi.")
                return

        print("Dergi bulunamadi.")

    def listele(self):

        if len(self.dergiler) == 0:
            print("Kayitli dergi yok.")
            return

        print("\n--- DERGI LISTESI ---")

        for dergi in self.dergiler:
            print(
                f"Ad: {dergi.ad} | "
                f"Yazar: {dergi.yazar} | "
                f"Sayi No: {dergi.sayi_no} | "
                f"Kategori: {dergi.kategori} | "
                f"Yayin Ayi: {dergi.yayin_ayi} | "
                f"Fiyat: {dergi.fiyat} | "
                f"Editor: {dergi.editor} | "
                f"ISSN: {dergi.issn} | "
                f"Periyot: {dergi.periyot} | "
                f"Ek Var mi: {dergi.ek_var_mi} | "
                f"Stok Adedi: {dergi.stok_adedi}"
            )



kitap_islem = KitapIslem()
dergi_islem = DergiIslem()


while True:

    Menu.goster()
    secim = input("Seciminizi girin (1-9): ")

    if secim == "1":
        kitap_islem.ekle()
    elif secim == "2":
        kitap_islem.sil()
    elif secim == "3":
        kitap_islem.guncelle()
    elif secim == "4":
        kitap_islem.listele()
    elif secim == "5":
        dergi_islem.ekle()
    elif secim == "6":
        dergi_islem.sil()
    elif secim == "7":
        dergi_islem.guncelle()
    elif secim == "8":
        dergi_islem.listele()
    elif secim == "9":
        print("Program kapatiliyor...")
        break
    else:
        print("Gecersiz secim.")