-- =====================================================================
-- Hobi Takip Sistemi — Veri Tabanı Dokümanı
-- MBP 207 Görsel Programlama Dönem Sonu Projesi · S3 · G06
-- Veri tabanı: SQLite (hobi_takip.db)
--
-- İçerik:
--   1. Tablo oluşturma (CREATE TABLE)
--   2. Örnek veriler (INSERT)
--   3. Uygulamanın kullandığı temel sorgular (VeriTabani sınıfı)
--
-- Tablolar arası ilişkiler (FOREIGN KEY):
--   seanslar.atolye_id          -> atolyeler.id
--   malzemeler.atolye_id        -> atolyeler.id
--   rezervasyonlar.seans_id     -> seanslar.id
--   rezervasyonlar.katilimci_id -> katilimcilar.id
-- =====================================================================

-- SQLite'ta yabancı anahtar kontrolü varsayılan olarak kapalıdır.
-- VeriTabani sınıfı bağlantıyı açtıktan hemen sonra bu komutu çalıştırır.
PRAGMA foreign_keys = ON;


-- =====================================================================
-- 1. TABLO OLUŞTURMA
-- Sıra önemlidir: bir FK'nin işaret ettiği tablo önce oluşturulur.
-- =====================================================================

CREATE TABLE IF NOT EXISTS atolyeler (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    ad        TEXT NOT NULL,
    kategori  TEXT NOT NULL,
    aciklama  TEXT
);

CREATE TABLE IF NOT EXISTS katilimcilar (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    ad       TEXT NOT NULL,
    soyad    TEXT NOT NULL,
    telefon  TEXT NOT NULL,
    eposta   TEXT
);

CREATE TABLE IF NOT EXISTS seanslar (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    atolye_id  INTEGER NOT NULL,
    tarih      TEXT NOT NULL,
    saat       TEXT NOT NULL,
    kontenjan  INTEGER NOT NULL CHECK (kontenjan > 0),
    egitmen    TEXT NOT NULL,
    FOREIGN KEY (atolye_id) REFERENCES atolyeler(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS rezervasyonlar (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    seans_id      INTEGER NOT NULL,
    katilimci_id  INTEGER NOT NULL,
    tarih         TEXT NOT NULL,
    durum         TEXT NOT NULL DEFAULT 'aktif',
    FOREIGN KEY (seans_id) REFERENCES seanslar(id) ON DELETE CASCADE,
    FOREIGN KEY (katilimci_id) REFERENCES katilimcilar(id) ON DELETE CASCADE,
    UNIQUE (seans_id, katilimci_id)   -- aynı kişi aynı seansa iki kez yazılamaz
);

CREATE TABLE IF NOT EXISTS malzemeler (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    atolye_id      INTEGER NOT NULL,
    ad             TEXT NOT NULL,
    stok           REAL NOT NULL DEFAULT 0 CHECK (stok >= 0),
    birim          TEXT NOT NULL,
    kritik_seviye  REAL NOT NULL DEFAULT 0,
    FOREIGN KEY (atolye_id) REFERENCES atolyeler(id) ON DELETE CASCADE
);


-- =====================================================================
-- 2. ÖRNEK VERİLER
-- =====================================================================

INSERT INTO atolyeler (ad, kategori, aciklama) VALUES
    ('Seramik Atölyesi', 'El Sanatları', 'Çark ve el şekillendirme'),
    ('Mum Yapımı',       'El Sanatları', 'Soya mumu ile kokulu mum'),
    ('Suluboya',         'Resim',        'Başlangıç seviyesi'),
    ('Ukulele',          'Müzik',        'Temel akorlar ve ritim');

INSERT INTO katilimcilar (ad, soyad, telefon, eposta) VALUES
    ('Ayşe',   'Yılmaz', '05321112233', 'ayse.yilmaz@ornek.com'),
    ('Mehmet', 'Çelik',  '05334445566', 'mehmet.celik@ornek.com'),
    ('Zeynep', 'Arslan', '05447778899', ''),
    ('Can',    'Öztürk', '05051234567', 'can.ozturk@ornek.com');

INSERT INTO seanslar (atolye_id, tarih, saat, kontenjan, egitmen) VALUES
    (1, '2026-12-26', '10:00', 8,  'Elif Kaya'),
    (1, '2026-12-27', '14:00', 2,  'Elif Kaya'),
    (2, '2026-12-27', '11:00', 6,  'Deniz Aydın'),
    (3, '2026-12-28', '13:30', 10, 'Murat Demir'),
    (4, '2026-12-29', '18:00', 5,  'Can Şahin');

INSERT INTO rezervasyonlar (seans_id, katilimci_id, tarih, durum) VALUES
    (1, 1, '2026-12-20', 'aktif'),
    (1, 2, '2026-12-20', 'aktif'),
    (2, 3, '2026-12-21', 'aktif'),
    (2, 4, '2026-12-21', 'aktif'),   -- 2 numaralı seans (kontenjan 2) artık dolu
    (3, 1, '2026-12-21', 'iptal'),
    (4, 2, '2026-12-22', 'aktif');

INSERT INTO malzemeler (atolye_id, ad, stok, birim, kritik_seviye) VALUES
    (1, 'Seramik çamuru',  25, 'kg',    10),
    (1, 'Sır boyası',       3, 'kutu',   5),   -- kritik seviyenin altında
    (2, 'Soya mumu',       12, 'kg',     4),
    (2, 'Fitil',           40, 'adet',  20),
    (3, 'Suluboya kağıdı', 40, 'adet',  20),
    (3, 'Fırça seti',       4, 'paket',  6),   -- kritik seviyenin altında
    (4, 'Ukulele teli',    12, 'paket',  4);


-- =====================================================================
-- 3. UYGULAMANIN KULLANDIĞI TEMEL SORGULAR
-- VeriTabani sınıfındaki metotlarda kullanılır. Uygulamada değerler
-- "?" yer tutucularıyla (parametreli sorgu) verilir; string birleştirme
-- kullanılmaz. Aşağıda her sorgunun parametreli hâli yorum satırında,
-- örnek değerlerle çalıştırılabilir hâli altında verilmiştir.
-- =====================================================================

-- ---------------------------------------------------------------- ATÖLYE
-- atolye_ekle:      INSERT INTO atolyeler (ad, kategori, aciklama) VALUES (?, ?, ?)
-- atolyeleri_getir: SELECT id, ad, kategori, aciklama FROM atolyeler
-- atolye_guncelle:  UPDATE atolyeler SET ad = ?, kategori = ?, aciklama = ? WHERE id = ?
-- atolye_sil:       DELETE FROM atolyeler WHERE id = ?
SELECT id, ad, kategori, aciklama FROM atolyeler;
UPDATE atolyeler SET ad = 'Suluboya', kategori = 'Resim', aciklama = 'Başlangıç ve orta seviye' WHERE id = 3;

-- ----------------------------------------------------------------- SEANS
-- seans_ekle:        INSERT INTO seanslar (atolye_id, tarih, saat, kontenjan, egitmen) VALUES (?, ?, ?, ?, ?)
-- seanslari_getir:   SELECT id, atolye_id, tarih, saat, kontenjan, egitmen FROM seanslar
-- seans_guncelle:    UPDATE seanslar SET atolye_id = ?, tarih = ?, saat = ?, kontenjan = ?, egitmen = ? WHERE id = ?
-- seans_sil:         DELETE FROM seanslar WHERE id = ?
-- dolu_sayisi_getir: SELECT COUNT(*) FROM rezervasyonlar WHERE seans_id = ? AND durum = 'aktif'
SELECT id, atolye_id, tarih, saat, kontenjan, egitmen FROM seanslar;
SELECT COUNT(*) FROM rezervasyonlar WHERE seans_id = 2 AND durum = 'aktif';

-- ------------------------------------------------------------- KATILIMCI
-- katilimci_ekle:      INSERT INTO katilimcilar (ad, soyad, telefon, eposta) VALUES (?, ?, ?, ?)
-- katilimcilari_getir: SELECT id, ad, soyad, telefon, eposta FROM katilimcilar
-- katilimci_guncelle:  UPDATE katilimcilar SET ad = ?, soyad = ?, telefon = ?, eposta = ? WHERE id = ?
-- katilimci_sil:       DELETE FROM katilimcilar WHERE id = ?
SELECT id, ad, soyad, telefon, eposta FROM katilimcilar;

-- ----------------------------------------------------------- REZERVASYON
-- rezervasyon_ekle:      INSERT INTO rezervasyonlar (seans_id, katilimci_id, tarih, durum) VALUES (?, ?, ?, ?)
-- rezervasyonlari_getir: SELECT id, seans_id, katilimci_id, tarih, durum FROM rezervasyonlar
-- rezervasyon_guncelle:  UPDATE rezervasyonlar SET seans_id = ?, katilimci_id = ?, tarih = ?, durum = ? WHERE id = ?
-- rezervasyon_sil:       DELETE FROM rezervasyonlar WHERE id = ?
SELECT id, seans_id, katilimci_id, tarih, durum FROM rezervasyonlar;
-- Örnek: "İptal Et" butonu 6 numaralı rezervasyonun durumunu 'iptal' yapar
UPDATE rezervasyonlar SET seans_id = 4, katilimci_id = 2, tarih = '2026-12-22', durum = 'iptal' WHERE id = 6;

-- --------------------------------------------------------------- MALZEME
-- malzeme_ekle:      INSERT INTO malzemeler (atolye_id, ad, stok, birim, kritik_seviye) VALUES (?, ?, ?, ?, ?)
-- malzemeleri_getir: SELECT id, atolye_id, ad, stok, birim, kritik_seviye FROM malzemeler
-- malzeme_guncelle:  UPDATE malzemeler SET atolye_id = ?, ad = ?, stok = ?, birim = ?, kritik_seviye = ? WHERE id = ?
-- malzeme_sil:       DELETE FROM malzemeler WHERE id = ?
SELECT id, atolye_id, ad, stok, birim, kritik_seviye FROM malzemeler;


-- =====================================================================
-- 4. İLİŞKİLERİ GÖSTEREN ÖRNEK SORGULAR (sunum ve kontrol amaçlı)
-- =====================================================================

-- Her seansın atölye adı, kontenjanı ve aktif rezervasyon sayısı
SELECT s.id, a.ad AS atolye, s.tarih, s.saat, s.kontenjan,
       (SELECT COUNT(*) FROM rezervasyonlar r
         WHERE r.seans_id = s.id AND r.durum = 'aktif') AS dolu
  FROM seanslar s
  JOIN atolyeler a ON a.id = s.atolye_id;

-- Kritik seviyenin altındaki malzemeler
SELECT a.ad AS atolye, m.ad AS malzeme, m.stok, m.kritik_seviye
  FROM malzemeler m
  JOIN atolyeler a ON a.id = m.atolye_id
 WHERE m.stok <= m.kritik_seviye;

-- FK kontrolü: var olmayan bir atölyeye seans eklemek hata verir
-- (PRAGMA foreign_keys = ON açıkken "FOREIGN KEY constraint failed")
-- INSERT INTO seanslar (atolye_id, tarih, saat, kontenjan, egitmen) VALUES (99, '2026-12-30', '10:00', 5, 'Deneme');
