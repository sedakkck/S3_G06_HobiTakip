# Hobi Takip Sistemi

**MBP 207 Görsel Programlama --- Dönem Sonu Projesi**\
**Section 3 · Grup 06**

**GitHub:**
[S3_G06_HobiTakip](https://github.com/sedakkck/S3_G06_HobiTakip)

## Projenin Amacı

Hobi Takip Sistemi; seramik, mum yapımı, resim ve müzik gibi hobi
atölyeleri düzenleyen bir işletmenin atölye, seans, katılımcı,
rezervasyon ve malzeme stok işlemlerini tek bir masaüstü uygulaması
üzerinden yönetebilmesi için geliştirilmiştir.

Uygulamada aşağıdaki temel iş kuralları uygulanır:

-   Kontenjanı dolan seansa yeni rezervasyon alınmaz.
-   Aynı katılımcı aynı seansa birden fazla kez kaydedilemez.
-   Rezervasyon iptal edildiğinde seansta yeniden yer açılır.
-   Seans kontenjanı, kayıtlı kişi sayısının altına düşürülemez.
-   Malzeme stoğu eksiye düşürülemez.
-   Kritik stok seviyesinin altındaki malzemeler kullanıcıya uyarı
    olarak gösterilir.

## Grup Üyeleri ve Görev Dağılımı

| Üye | GitHub | Back-end sınıfları | Arayüz | Dokümantasyon |
|---|---|---|---|---|
| Eylül Belge | `eyllbelge` | `VeriTabani`, `Atolye`, `Seans` | `atolye_ekrani.py` | `veritabani.sql` |
| Seda Koçak | `sedakkck` | `Kisi`, `Katilimci`, `Egitmen`, `Rezervasyon` | `rezervasyon_ekrani.py` | `sinif_diyagrami.pdf` |
| Elif Deniz Cihan | `elifwdeniz-oss` | `Malzeme` | `malzeme_ekrani.py`, `ana_pencere.py`, `main.py` | `README.md`, `ekran_goruntuleri.pdf` |

Sunum dosyası ortak hazırlanmıştır. Her grup üyesi sunumda kendi
geliştirdiği sınıfları anlatır.

## Kullanılan Teknolojiler

-   **Programlama dili:** Python 3
-   **GUI:** CustomTkinter
-   **Veri tabanı:** SQLite (`hobi_takip.db`)
-   **Geliştirme ortamı:** PyCharm
-   **Sürüm kontrolü:** Git ve GitHub (PyCharm üzerinden)

## Kurulum ve Çalıştırma

1.  Teslim edilen zip dosyasını açın.

2.  Zip içindeki `kod/` klasörünü PyCharm'da açın.

3.  Projenin bağımlılıklarını yükleyin. PyCharm'daki **Install
    requirements** uyarısını kabul edebilir veya Terminal üzerinden
    aşağıdaki komutu çalıştırabilirsiniz:

    ``` bash
    pip install -r requirements.txt
    ```

4.  `main.py` dosyasını çalıştırın.

`kod/` klasöründeki `hobi_takip.db` veri tabanı dosyası örnek veriler içerir.
Veri tabanı dosyası bulunmadığında uygulama, gerekli tabloları ilk
açılışta oluşturur.

## Uygulamanın Temel Özellikleri

Uygulama tek pencere içerisinde üç ana sekmeden oluşur. Her sekmede
ilgili kayıtlar arayüz üzerinden eklenebilir, listelenebilir,
güncellenebilir ve silinebilir.

### Atölye / Seans

Atölye ve seans kayıtları bu ekrandan yönetilir. Seans tablosunda dolu
ve boş yer sayıları aktif rezervasyonlara göre hesaplanır. Kontenjanı
dolan seanslar kırmızı renkle gösterilir.

### Katılımcı / Rezervasyon

Katılımcı kayıtları telefon ve e-posta bilgileriyle oluşturulur. Seçilen
katılımcı için uygun seansa rezervasyon yapılabilir. İptal edilen
rezervasyonlar listede gri renkte gösterilir ve ilgili seansın
kontenjanında yeniden yer açılır.

### Malzeme

Malzemeler ilgili atölyeyle birlikte listelenir. Stok hareketi alanından
malzeme stoğu artırılabilir veya azaltılabilir. Kritik seviyenin
altındaki malzemeler kırmızı renkte ve "KRİTİK" durumuyla gösterilir.

### İş Kuralı Kontrolleri

Kontenjanı dolmuş bir seansa rezervasyon yapılmak istendiğinde uygulama
işlemi engeller ve kullanıcıya "Bu seansın kontenjanı dolu." uyarısını
gösterir.

Stoktaki miktardan daha fazla malzeme düşülmek istendiğinde işlem
reddedilir ve kullanıcıya yetersiz stok uyarısı gösterilir.

Hatalı girişlerde (boş ad, geçersiz telefon, yetersiz stok vb.) uygulama
kapanmaz; kullanıcıya açıklayıcı bir uyarı gösterilir.

## Proje Yapısı ve Teknik Özellikler

Proje, iş mantığı, veri tabanı işlemleri ve arayüz kodları birbirinden
ayrılacak şekilde düzenlenmiştir. İş kuralları model sınıflarında, SQL
işlemleri `VeriTabani` sınıfında, arayüz işlemleri ise GUI dosyalarında
yer alır.

| Katman | Dosyalar |
|---|---|
| Model (iş mantığı) | `kisi.py`, `atolye.py`, `seans.py`, `rezervasyon.py`, `malzeme.py` |
| Veri tabanı | `veritabani.py` |
| Arayüz | `main.py`, `ana_pencere.py`, `atolye_ekrani.py`, `rezervasyon_ekrani.py`, `malzeme_ekrani.py` |

### Nesne Yönelimli Programlama (OOP)

-   GUI sınıfları hariç toplam 8 sınıf bulunmaktadır.
-   `Katilimci` ve `Egitmen` sınıfları, `Kisi` sınıfından kalıtım alır.
-   Kapsülleme için `@property` getter ve setter yapıları kullanılır.
-   Kurallara uymayan değerler `ValueError` ile reddedilir.

Sınıflar arasındaki ilişkiler `sinif_diyagrami.pdf` dosyasında
gösterilmiştir.

### Veri Tabanı

SQLite veri tabanında 5 tablo bulunmaktadır:

-   `atolyeler`
-   `seanslar`
-   `katilimcilar`
-   `rezervasyonlar`
-   `malzemeler`

Tablolar arasında 4 yabancı anahtar (foreign key) ilişkisi vardır. SQL
sorgularında parametreli sorgulama için `?` yer tutucuları
kullanılmıştır. Tablo yapıları, örnek veriler ve sorgular
`veritabani.sql` dosyasında bulunmaktadır.

## Teslim Dosyaları

| Dosya | İçerik |
|---|---|
| `kod/` | Projenin tüm Python dosyaları, `requirements.txt` ve örnek verili `hobi_takip.db` |
| `README.md` | Bu dosya |
| `veritabani.sql` | Tablo oluşturma komutları, örnek veriler ve temel sorgular |
| `sinif_diyagrami.pdf` | UML sınıf diyagramı (model, veri tabanı ve arayüz sınıfları ile aralarındaki ilişkiler) |
| `ekran_goruntuleri.pdf` | Uygulamanın üç sekmesi ve iş kuralı uyarılarının ekran görüntüleri |
| `sunum.pdf` | Proje sunumu (amaç, mimari, veri tabanı, sınıf tasarımı, ekranlar, görev dağılımı) |
| `commit_gecmisi.pdf` | GitHub commit geçmişinin dökümü |

## Yapay Zekâ Kullanım Beyanı

**Kullanılan araç:** Claude (Anthropic)

-   **Arayüz:** `atolye_ekrani.py`, `rezervasyon_ekrani.py`,
    `malzeme_ekrani.py` ve `ana_pencere.py` dosyalarının arayüz kodları
    Claude desteğiyle oluşturulmuştur.
-   **Veri tabanı:** Tablo şemasının, SQL sorgularının sözdiziminin ve
    `veritabani.sql` dosyasının hazırlanmasında Claude'dan
    yararlanılmıştır.
-   **Back-end (OOP sınıfları):* Model sınıflarında YZ kullanımı üye
    bazında aşağıda belirtilmiştir.
    -   *Eylül Belge:* VeriTabani, Atolye ve Seans sınıflarının
        kodlarını kendisi yazmıştır. Claude yalnızca kavramsal danışma
        (soru-cevap ile tasarım düşünme) ve sunum provası için
        kullanılmıştır; kod üretimi ve hata ayıklama için kullanılmamıştır.
    -   *Seda Koçak:* Kisi, Katilimci, Egitmen ve Rezervasyon
        sınıflarının kodlarını kendisi yazmıştır.
    -   *Elif Deniz Cihan:* Malzeme sınıfının kodunu kendisi
        yazmıştır.
        
-   **Dokümantasyon ve sunum:** README taslağı, sınıf diyagramı
    (`sinif_diyagrami.pdf`), ekran görüntüleri PDF'inin düzeni ve sunum
    görselleri Claude desteğiyle hazırlanmış, grup üyeleri tarafından
    proje içeriğine uygun şekilde düzenlenmiştir.
