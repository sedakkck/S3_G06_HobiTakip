import sqlite3

class VeriTabani:
    def __init__(self, dosya_adi="hobi_takip.db"):
        self.baglanti = sqlite3.connect(dosya_adi)
        self.imlec = self.baglanti.cursor()
        self.imlec.execute("PRAGMA foreign_keys = ON")
        self.tablolari_olustur()

    def tablolari_olustur(self):
        # 1. Atölyeler
        self.imlec.execute("""
        CREATE TABLE IF NOT EXISTS atolyeler (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
                ad TEXT NOT NULL,
                kategori TEXT NOT NULL,
                aciklama TEXT
            )
            """)

        # 2. Katılımcılar
        self.imlec.execute("""
            CREATE TABLE IF NOT EXISTS katilimcilar (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ad TEXT NOT NULL,
                soyad TEXT NOT NULL,
                telefon TEXT NOT NULL,
                eposta TEXT
            )
            """)

        # 3. Seanslar
        self.imlec.execute("""
            CREATE TABLE IF NOT EXISTS seanslar (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                atolye_id INTEGER NOT NULL,
                tarih TEXT NOT NULL,
                saat TEXT NOT NULL,
                kontenjan INTEGER NOT NULL CHECK (kontenjan > 
                0),
                egitmen TEXT NOT NULL,
                FOREIGN KEY (atolye_id) REFERENCES 
            atolyeler(id) ON DELETE CASCADE
            )
            """)

        # 4. Rezervasyonlar
        self.imlec.execute("""
            CREATE TABLE IF NOT EXISTS rezervasyonlar (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                seans_id INTEGER NOT NULL,
                katilimci_id INTEGER NOT NULL,
                tarih TEXT NOT NULL,
                durum TEXT NOT NULL DEFAULT 'aktif',
                FOREIGN KEY (seans_id) REFERENCES seanslar(id) 
            ON DELETE CASCADE,
                FOREIGN KEY (katilimci_id) REFERENCES 
            katilimcilar(id) ON DELETE CASCADE,
                UNIQUE (seans_id, katilimci_id)
            )
            """)

        # 5. Malzemeler
        self.imlec.execute("""
            CREATE TABLE IF NOT EXISTS malzemeler (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                atolye_id INTEGER NOT NULL,
                ad TEXT NOT NULL,
                stok REAL NOT NULL DEFAULT 0 CHECK (stok >= 0),
                birim TEXT NOT NULL,
                kritik_seviye REAL NOT NULL DEFAULT 0,
                FOREIGN KEY (atolye_id) REFERENCES 
            atolyeler(id) ON DELETE CASCADE
            )
            """)

        self.baglanti.commit()

    def atolye_ekle(self, atolye):
        sorgu = "INSERT INTO atolyeler (ad, kategori, aciklama) VALUES (?, ?, ?)"
        self.imlec.execute(sorgu, (atolye.ad, atolye.kategori, atolye.aciklama))
        self.baglanti.commit()

    def atolyeleri_getir(self):
        sorgu = "SELECT id, ad, kategori, aciklama FROM atolyeler"
        self.imlec.execute(sorgu)
        return self.imlec.fetchall()

    def atolye_guncelle(self,atolye):
        sorgu = "UPDATE atolyeler SET ad = ?, kategori = ?, aciklama = ? WHERE id = ?"
        self.imlec.execute(sorgu, (atolye.ad, atolye.kategori, atolye.aciklama, atolye.id))
        self.baglanti.commit()

    def atolye_sil(self,atolye_id):
        sorgu = "DELETE FROM atolyeler WHERE id = ?"
        self.imlec.execute(sorgu, (atolye_id,))
        self.baglanti.commit()

    def seans_ekle(self, seans):
        sorgu = "INSERT INTO seanslar (atolye_id, tarih, saat, kontenjan, egitmen) VALUES (?, ?, ?, ?, ?)"
        self.imlec.execute(sorgu, (seans.atolye_id, seans.tarih, seans.saat, seans.kontenjan, seans.egitmen))
        self.baglanti.commit()

    def seanslari_getir(self):
        sorgu = "SELECT id, atolye_id, tarih, saat, kontenjan, egitmen FROM seanslar"
        self.imlec.execute(sorgu)
        return self.imlec.fetchall()

    def seans_guncelle(self,seans):
        sorgu = "UPDATE seanslar SET atolye_id = ?, tarih = ?, saat = ?, kontenjan = ?, egitmen = ? WHERE id = ?"
        self.imlec.execute(sorgu, (seans.atolye_id, seans.tarih, seans.saat, seans.kontenjan, seans.egitmen, seans.id))
        self.baglanti.commit()

    def seans_sil(self,seans_id):
        sorgu = "DELETE FROM seanslar WHERE id = ?"
        self.imlec.execute(sorgu, (seans_id,))
        self.baglanti.commit()

    def dolu_sayisi_getir(self, seans_id):
        sorgu = "SELECT COUNT(*) FROM rezervasyonlar WHERE seans_id  = ? AND durum = 'aktif'"
        self.imlec.execute(sorgu, (seans_id,))
        return self.imlec.fetchone()[0]

    def katilimci_ekle(self,katilimci):
        sorgu = "INSERT INTO katilimcilar (ad, soyad, telefon, eposta) VALUES (?, ?, ?, ?)"
        self.imlec.execute(sorgu, (katilimci.ad, katilimci.soyad, katilimci.telefon, katilimci.eposta))
        self.baglanti.commit()

    def katilimcilari_getir(self):
        sorgu = "SELECT id, ad, soyad, telefon, eposta FROM katilimcilar"
        self.imlec.execute(sorgu)
        return self.imlec.fetchall()

    def katilimci_guncelle(self, katilimci):
        sorgu = "UPDATE katilimcilar SET ad = ?, soyad = ?, telefon = ?, eposta = ? WHERE id = ?"
        self.imlec.execute(sorgu, (katilimci.ad, katilimci.soyad, katilimci.telefon, katilimci.eposta, katilimci.id))
        self.baglanti.commit()

    def katilimci_sil(self, katilimci_id):
        sorgu = "DELETE FROM katilimcilar WHERE id = ?"
        self.imlec.execute(sorgu, (katilimci_id,))
        self.baglanti.commit()

    def rezervasyon_ekle(self, rezervasyon):
        sorgu = "INSERT INTO rezervasyonlar (seans_id, katilimci_id, tarih, durum) VALUES (?, ?, ?, ?)"
        self.imlec.execute(sorgu, (rezervasyon.seans_id, rezervasyon.katilimci_id, rezervasyon.tarih, rezervasyon.durum))
        self.baglanti.commit()

    def rezervasyonlari_getir(self):
        sorgu = "SELECT id, seans_id, katilimci_id, tarih, durum FROM rezervasyonlar"
        self.imlec.execute(sorgu)
        return self.imlec.fetchall()

    def rezervasyon_guncelle(self, rezervasyon):
        sorgu = "UPDATE rezervasyonlar SET seans_id = ?, katilimci_id = ?, tarih = ?, durum = ? WHERE id = ?"
        self.imlec.execute(sorgu, (rezervasyon.seans_id, rezervasyon.katilimci_id, rezervasyon.tarih, rezervasyon.durum, rezervasyon.id))
        self.baglanti.commit()

    def rezervasyon_sil(self, rezervasyon_id):
        sorgu = "DELETE FROM rezervasyonlar WHERE id = ?"
        self.imlec.execute(sorgu, (rezervasyon_id,))
        self.baglanti.commit()

    def malzeme_ekle(self, malzeme):
        sorgu = "INSERT INTO malzemeler (atolye_id, ad, stok, birim, kritik_seviye) VALUES (?, ?, ?, ?, ?)"
        self.imlec.execute(sorgu, (malzeme.atolye_id, malzeme.ad, malzeme.stok, malzeme.birim, malzeme.kritik_seviye))
        self.baglanti.commit()

    def malzemeleri_getir(self):
        sorgu = "SELECT id, atolye_id, ad, stok, birim, kritik_seviye FROM malzemeler"
        self.imlec.execute(sorgu)
        return self.imlec.fetchall()

    def malzeme_guncelle(self,malzeme):
        sorgu = "UPDATE malzemeler SET atolye_id = ?, ad = ?, stok = ?, birim = ?, kritik_seviye = ? WHERE id = ?"
        self.imlec.execute(sorgu, (malzeme.atolye_id, malzeme.ad, malzeme.stok, malzeme.birim, malzeme.kritik_seviye, malzeme.id))
        self.baglanti.commit()

    def malzeme_sil(self,malzeme_id):
        sorgu = "DELETE FROM malzemeler WHERE id = ?"
        self.imlec.execute(sorgu, (malzeme_id,))
        self.baglanti.commit()

    def kapat(self):
        self.baglanti.close()