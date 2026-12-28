<p align="center">
  <img src="./resimler/banner.png" alt="KöşeAI Tanıtım Kapağı" width="100%">
</p>

# KöşeAI

Windows masaüstü ve iPhone için otomatik güncellenen bilgi aracı. Yapay zeka (Gemini) tarafından **GitHub Actions** üzerinden düzenli olarak üretilen Tarih, İngilizce, Genel Kültür, KPSS ve Bilim bilgilerini tek tıkla gösterir.

## Neden KöşeAI?
![Neden KöşeAI](./resimler/ozellikler.png)

## Bilgi Kategorileri
![Bilgi Kategorileri](./resimler/kategoriler.png)

## Nasıl Çalışır?
![Nasıl Çalışır](./resimler/nasil-calisir.png)

- **Bilgi Havuzu:** Tüm bilgiler bu repodaki [`bilgiler.txt`](./bilgiler.txt) dosyasında tutulur.
- **Otomatik Güncelleme:** GitHub Actions (`.github/workflows/otomatik-guncelle.yml`) her gün Türkiye saatiyle **09:00** ve **21:00**'de `guncelle.py` betiğini çalıştırır, yeni bilgiler üretip otomatik olarak `bilgiler.txt` dosyasına ekler.
- **Canlı Veri:** iPhone kestirmesi doğrudan güncel `bilgiler.txt` dosyasından rastgele bir satır çekip bildirim olarak gösterir.

## Kurulum ve Kullanım

### Windows (Masaüstü Uygulaması)
![Windows Kurulum Rehberi](./resimler/windows-kurulum.png)

1. [Releases](https://github.com/semiihhan/koseai/releases) sayfasına git.
2. **`KoseAI.exe`** dosyasını indirip çalıştır. Kurulum veya Python gerektirmez.

### iPhone (Tek Tıkla Bildirim Kestirmesi)
![iPhone Kurulum Rehberi](./resimler/iphone-kurulum.png)

1. iPhone'undan şu bağlantıya tıkla: **[KöşeAI Bilgi Kestirmesini Ekle](https://www.icloud.com/shortcuts/027235e7e59645ff9e16ea1c7f03acad)**
2. Açılan ekranda **"Kestirmeyi Ekle"** butonuna bas.
3. Ana ekrana basılı tutup **Düzenle → Araç Takımı Ekle → Kestirmeler** yolundan **KöşeAI Bilgi** butonunu ekle.

## Her Yerde Seninle
![Her Yerde Seninle](./resimler/kullanim.png)

## Sıkça Sorulan Sorular
![Sıkça Sorulan Sorular](./resimler/sss.png)
