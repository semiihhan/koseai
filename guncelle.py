import os
import json
import urllib.request

API_KEY = os.environ.get("GEMINI_API_KEY")
if not API_KEY:
    raise ValueError("GEMINI_API_KEY bulunamadı!")

# Mevcut bilgileri oku (tekrar etmesin diye)
dosya_yolu = "bilgiler.txt"
mevcut = set()
if os.path.exists(dosya_yolu):
    with open(dosya_yolu, "r", encoding="utf-8") as f:
        for satir in f:
            s = satir.strip()
            if s:
                mevcut.add(s)

prompt = """
Türkçe olarak kısa, net, akılda kalıcı ve kesinlikle doğru 20 adet yeni bilgi yaz.
Kategoriler: [Tarih], [İngilizce], [Genel Kültür], [KPSS], [Bilim]
Kurallar:
- Her satırda SADECE bir bilgi olsun.
- Format tam olarak şöyle olsun: [Kategori] Bilgi metni.
- Başlık, numara, madde işareti, yıldız (*) veya ekstra açıklama KOYMA.
- İngilizce kelimeler için format: [İngilizce] Kelime (türü): Türkçe anlamı.
"""

url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={API_KEY}"
data = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode("utf-8")
req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})

with urllib.request.urlopen(req) as resp:
    sonuc = json.loads(resp.read().decode("utf-8"))

metin = sonuc["candidates"][0]["content"]["parts"][0]["text"]

eklenen = 0
yeni_satirlar = []
for satir in metin.splitlines():
    s = satir.strip().lstrip("-*0123456789. ")
    if s.startswith("[") and "]" in s and s not in mevcut:
        yeni_satirlar.append(s)
        mevcut.add(s)
        eklenen += 1

if yeni_satirlar:
    with open(dosya_yolu, "a", encoding="utf-8") as f:
        for s in yeni_satirlar:
            f.write("\n" + s)

print(f"{eklenen} yeni bilgi eklendi. Toplam: {len(mevcut)}")
