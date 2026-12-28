import tkinter as tk
from tkinter import messagebox
import json
import random
import os
import threading
import subprocess
import urllib.request
import urllib.error
import re
from datetime import date

CONFIG_FILE = "config.json"
SAVE_FILE = "bilgi_ilerleme.json"

SAGLAYICILAR = {
    "Gemini": {
        "model": "gemini-3.5-flash-lite",
        "base_url": "https://generativelanguage.googleapis.com/v1beta/models",
    },
    "Groq": {
        "model": "llama-3.3-70b-versatile",
        "base_url": "https://api.groq.com/openai/v1/chat/completions",
    },
    "OpenRouter": {
        "model": "meta-llama/llama-3.3-70b-instruct:free",
        "base_url": "https://openrouter.ai/api/v1/chat/completions",
    },
    "Custom (OpenAI Uyumlu)": {
        "model": "llama3.2",
        "base_url": "http://localhost:11434/v1/chat/completions",
    },
}

TEMALAR = {
    "Koyu": {
        "bg": "#181825",
        "bar": "#11111b",
        "fg": "#cdd6f4",
        "sub": "#a6adc8",
        "accent": "#89b4fa",
        "btn_bg": "#313244",
        "ok": "#a6e3a1",
        "warn": "#f9e2af",
        "err": "#f38ba8",
        "bar_fg": "#11111b",
    },
    "Açık": {
        "bg": "#f5f7fb",
        "bar": "#e2e8f0",
        "fg": "#1e293b",
        "sub": "#475569",
        "accent": "#2563eb",
        "btn_bg": "#cbd5e1",
        "ok": "#22c55e",
        "warn": "#eab308",
        "err": "#ef4444",
        "bar_fg": "#ffffff",
    },
}

YEDEK_BILGILER = [
    {"kategori": "Tarih", "metin": "İstanbul'un fethi 29 Mayıs 1453 yılında Fatih Sultan Mehmet tarafından gerçekleştirilmiştir.", "soru": "İstanbul hangi yılda fethedilmiştir?", "secenekler": ["1453", "1071", "1299", "1517"], "cevap": "1453", "detay": "21 yaşındaki Fatih Sultan Mehmet, 53 günlük kuşatmanın ardından Doğu Roma (Bizans) İmparatorluğu'na son verdi. Bu olay Orta Çağ'ın kapanıp Yeni Çağ'ın başlamasında dönüm noktası kabul edilir."},
    {"kategori": "Tarih", "metin": "Malazgirt Meydan Muharebesi 1071 yılında Büyük Selçuklu ile Bizans arasında yapılmıştır.", "soru": "Malazgirt Savaşı hangi yılda yapıldı?", "secenekler": ["1071", "1176", "1243", "1302"], "cevap": "1071", "detay": "Sultan Alparslan komutasındaki Selçuklu ordusu, Bizans'ı yenerek Anadolu'nun kapılarını Türklere açmıştır."},
    {"kategori": "Tarih", "metin": "Türkiye Cumhuriyeti 29 Ekim 1923 tarihinde ilan edilmiştir.", "soru": "Türkiye Cumhuriyeti hangi yıl ilan edildi?", "secenekler": ["1923", "1920", "1919", "1924"], "cevap": "1923", "detay": "TBMM'de yapılan anayasa değişikliği ile yönetim biçimi Cumhuriyet olarak belirlenmiş ve Mustafa Kemal Atatürk ilk Cumhurbaşkanı seçilmiştir."},
    {"kategori": "İngilizce", "metin": "Resilient (sıfat): Zorluklara karşı dayanıklı, çabuk toparlanan anlamına gelir.", "soru": "'Resilient' kelimesinin Türkçe karşılığı nedir?", "secenekler": ["Dayanıklı", "Kırılgan", "Hızlı", "Sessiz"], "cevap": "Dayanıklı", "detay": "Örnek cümle: 'She is very resilient after setbacks.' (Aksiliklerden sonra çok çabuk toparlanır / dayanıklıdır.)"},
    {"kategori": "İngilizce", "metin": "Inevitable (sıfat): Kaçınılmaz, önlenemez demektir.", "soru": "'Inevitable' ne demektir?", "secenekler": ["Kaçınılmaz", "Geçici", "Zorunlu", "Faydalı"], "cevap": "Kaçınılmaz", "detay": "Örnek cümle: 'Change is inevitable.' (Değişim kaçınılmazdır.)"},
    {"kategori": "İngilizce", "metin": "Crucial (sıfat): Çok önemli, kritik, hayati demektir.", "soru": "'Crucial' kelimesinin Türkçe karşılığı nedir?", "secenekler": ["Hayati / Kritik", "Basit", "Sıradan", "Yavaş"], "cevap": "Hayati / Kritik", "detay": "Örnek cümle: 'Timing is crucial in this project.' (Bu projede zamanlama hayati öneme sahip.)"},
    {"kategori": "Genel Kültür", "metin": "Dünyanın en derin noktası Pasifik Okyanusu'ndaki Mariana Çukuru'dur (~10.994 metre).", "soru": "Dünyanın en derin noktası neresidir?", "secenekler": ["Mariana Çukuru", "Tonga Çukuru", "Porto Riko Çukuru", "Java Çukuru"], "cevap": "Mariana Çukuru", "detay": "O kadar derindir ki Everest Dağı'nı içine koyarsanız zirvesinin üzerinde hâlâ yaklaşık 2 kilometre su kalır."},
    {"kategori": "Genel Kültür", "metin": "Işık saniyede yaklaşık 300.000 kilometre hızla hareket eder.", "soru": "Işık saniyede yaklaşık kaç km yol alır?", "secenekler": ["300.000 km", "150.000 km", "30.000 km", "1.000.000 km"], "cevap": "300.000 km", "detay": "Bu hızla ışık, Dünya'nın çevresini tek bir saniyede yaklaşık 7,5 kez dolaşabilir."},
    {"kategori": "KPSS", "metin": "1982 Anayasası'na göre TBMM milletvekili sayısı 600'dür ve seçimler 5 yılda bir yapılır.", "soru": "Güncel anayasaya göre TBMM milletvekili sayısı kaçtır?", "secenekler": ["600", "550", "450", "650"], "cevap": "600", "detay": "2017 anayasa değişikliği ile milletvekili sayısı 550'den 600'e çıkarılmış, seçilme yaşı 18'e indirilmiş ve seçim dönemi 4 yıldan 5 yıla çıkarılmıştır."},
    {"kategori": "KPSS", "metin": "Türkiye'nin en uzun kara sınırı Suriye iledir (yaklaşık 911 km).", "soru": "Türkiye'nin en uzun kara sınırı hangi ülke iledir?", "secenekler": ["Suriye", "İran", "Irak", "Yunanistan"], "cevap": "Suriye", "detay": "En kısa kara sınırımız ise yaklaşık 17 km ile Nahçıvan (Azerbaycan) iledir; KPSS'de sıkça karşılaştırmalı sorulur."},
]


def config_yukle():
    varsayilan = {
        "provider": "Gemini",
        "api_key": "",
        "model": SAGLAYICILAR["Gemini"]["model"],
        "base_url": SAGLAYICILAR["Gemini"]["base_url"],
        "sure_saniye": 45,
        "alpha": 0.80,
        "tema": "Koyu",
        "gunluk_hedef": 5,
    }
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                varsayilan.update(json.load(f))
        except Exception:
            pass
    return varsayilan


def config_kaydet(cfg):
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(cfg, f, ensure_ascii=False, indent=2)


def sesli_oku_windows(metin):
    temiz = metin.replace("'", "''").replace('"', '').replace("\n", " ")
    def calistir():
        try:
            ps_cmd = (
                "Add-Type -AssemblyName System.Speech; "
                "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
                f"$s.Speak('{temiz}')"
            )
            creation_flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
            subprocess.run(["powershell", "-Command", ps_cmd], creationflags=creation_flags, timeout=20)
        except Exception:
            pass
    threading.Thread(target=calistir, daemon=True).start()


def json_ayikla(metin):
    metin = metin.strip()
    eslesme = re.search(r"\{.*\}", metin, re.DOTALL)
    if eslesme:
        metin = eslesme.group(0)
    data = json.loads(metin)
    if all(k in data for k in ("kategori", "metin", "soru", "secenekler", "cevap")):
        return data
    return None


def ai_istek_gonder(cfg, prompt, json_modu=False):
    api_key = cfg.get("api_key", "").strip()
    provider = cfg.get("provider", "Gemini")
    model = cfg.get("model", "").strip()
    base_url = cfg.get("base_url", "").strip()

    if provider != "Custom (OpenAI Uyumlu)" and not api_key:
        return None

    if provider == "Gemini":
        url = f"{base_url.rstrip('/')}/{model}:generateContent?key={api_key}"
        gen_cfg = {"temperature": 0.8}
        if json_modu:
            gen_cfg["responseMimeType"] = "application/json"
        body = {"contents": [{"parts": [{"text": prompt}]}], "generationConfig": gen_cfg}
        req = urllib.request.Request(
            url, data=json.dumps(body).encode("utf-8"),
            headers={"Content-Type": "application/json"}, method="POST"
        )
        with urllib.request.urlopen(req, timeout=18) as resp:
            raw = json.loads(resp.read().decode("utf-8"))
            return raw["candidates"][0]["content"]["parts"][0]["text"]
    else:
        headers = {"Content-Type": "application/json"}
        if api_key:
            headers["Authorization"] = f"Bearer {api_key}"
        body = {"model": model, "messages": [{"role": "user", "content": prompt}], "temperature": 0.8}
        req = urllib.request.Request(
            base_url, data=json.dumps(body).encode("utf-8"),
            headers=headers, method="POST"
        )
        with urllib.request.urlopen(req, timeout=18) as resp:
            raw = json.loads(resp.read().decode("utf-8"))
            return raw["choices"][0]["message"]["content"]


def ai_bilgi_uret(cfg, kategori, son_konular):
    if kategori == "Tümü":
        kategori = random.choice(["İngilizce", "Genel Kültür", "Tarih", "KPSS"])
    yasak = ", ".join(son_konular[-6:]) if son_konular else "yok"
    prompt = (
        f"Bana '{kategori}' kategorisinde kısa, tek cümlelik (max 140 karakter) bir hap bilgi ve "
        f"4 şıklı bir soru üret. Tekrar etme: {yasak}. Sadece JSON ver: "
        f'{{"kategori": "{kategori}", "metin": "...", "soru": "...", '
        f'"secenekler": ["a","b","c","d"], "cevap": "doğru şık"}}'
    )
    text = ai_istek_gonder(cfg, prompt, json_modu=True)
    return json_ayikla(text) if text else None


class KoseAI:
    def __init__(self, root):
        self.root = root
        self.cfg = config_yukle()
        self.tema = TEMALAR.get(self.cfg.get("tema", "Koyu"), TEMALAR["Koyu"])

        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.attributes("-alpha", float(self.cfg.get("alpha", 0.80)))
        self.root.configure(bg=self.tema["bg"])

        self.genislik, self.yukseklik = 365, 395
        ekran_g = self.root.winfo_screenwidth()
        self.root.geometry(f"{self.genislik}x{self.yukseklik}+{ekran_g - self.genislik - 20}+40")

        self.veri = self.ilerleme_yukle()
        self.secili_kategori = "Tümü"
        self.gecmis = []
        self.gecmis_idx = -1
        self.aktif_bilgi = None
        self.son_konular = []
        self.test_modu_aktif = False  # Sürekli test modu
        self.quiz_ekranda = False
        self.duraklatildi = False
        self.yukleniyor = False
        self.kucuk_mod = False
        self.zamanlayici = None
        self._x = 0
        self._y = 0
        self._rx = 0
        self._ry = 0

        self.arayuz_kur()
        self.yeni_bilgi_getir(xp_ver=False)

    def ilerleme_yukle(self):
        bugun = str(date.today())
        if os.path.exists(SAVE_FILE):
            try:
                with open(SAVE_FILE, "r", encoding="utf-8") as f:
                    d = json.load(f)
                if d.get("son_tarih") != bugun:
                    d["bugun_okunan"] = 0
                    d["son_tarih"] = bugun
                d.setdefault("favoriler", [])
                return d
            except Exception:
                pass
        return {"xp": 0, "seri": 0, "bugun_okunan": 0, "son_tarih": bugun, "favoriler": []}

    def ilerleme_kaydet(self):
        with open(SAVE_FILE, "w", encoding="utf-8") as f:
            json.dump(self.veri, f, ensure_ascii=False, indent=2)

    def seviye_hesapla(self):
        return (self.veri["xp"] // 100) + 1

    def arayuz_kur(self):
        t = self.tema
        self.ana_frame = tk.Frame(self.root, bg=t["bg"])
        self.ana_frame.pack(fill="both", expand=True)

        self.mini_btn = tk.Button(
            self.root, text="✦ KöşeAI", bg=t["bar"], fg=t["accent"],
            bd=1, relief="solid", font=("Segoe UI", 9, "bold"),
            padx=12, pady=6, command=self.simge_modu_degis, cursor="hand2"
        )

        # Üst Bar
        self.ust_bar = tk.Frame(self.ana_frame, bg=t["bar"], height=30)
        self.ust_bar.pack(fill="x")
        self.ust_bar.bind("<Button-1>", self.surukle_basla)
        self.ust_bar.bind("<B1-Motion>", self.surukle_hareket)

        self.lbl_stat = tk.Label(self.ust_bar, text="", bg=t["bar"], fg=t["fg"], font=("Segoe UI", 9, "bold"))
        self.lbl_stat.pack(side="left", padx=8, pady=4)
        self.lbl_stat.bind("<Button-1>", self.surukle_basla)
        self.lbl_stat.bind("<B1-Motion>", self.surukle_hareket)

        self.btn_kapat = tk.Button(self.ust_bar, text="✕", bg=t["bar"], fg=t["err"], bd=0, font=("Segoe UI", 9, "bold"), command=self.root.destroy, cursor="hand2")
        self.btn_kapat.pack(side="right", padx=6)
        self.btn_kucult = tk.Button(self.ust_bar, text="—", bg=t["bar"], fg=t["warn"], bd=0, font=("Segoe UI", 9, "bold"), command=self.simge_modu_degis, cursor="hand2")
        self.btn_kucult.pack(side="right", padx=2)
        self.btn_ayar = tk.Button(self.ust_bar, text="⚙", bg=t["bar"], fg=t["sub"], bd=0, font=("Segoe UI", 10), command=self.ayarlar_ac, cursor="hand2")
        self.btn_ayar.pack(side="right", padx=2)

        # Günlük Hedef Çubuğu
        self.hedef_frame = tk.Frame(self.ana_frame, bg=t["bg"])
        self.hedef_frame.pack(fill="x", padx=12, pady=(6, 0))
        self.lbl_hedef = tk.Label(self.hedef_frame, text="", bg=t["bg"], fg=t["sub"], font=("Segoe UI", 7))
        self.lbl_hedef.pack(side="right")
        self.bar_canvas = tk.Canvas(self.hedef_frame, height=6, bg=t["btn_bg"], highlightthickness=0)
        self.bar_canvas.pack(side="left", fill="x", expand=True, padx=(0, 8), pady=3)
        self.bar_rect = self.bar_canvas.create_rectangle(0, 0, 0, 6, fill=t["ok"], width=0)

        # Kategori & Favorilerim Buton Satırı
        self.kat_frame = tk.Frame(self.ana_frame, bg=t["bg"])
        self.kat_frame.pack(fill="x", padx=12, pady=(6, 2))

        self.lbl_kat = tk.Label(self.kat_frame, text="KÖŞE AI", bg=t["btn_bg"], fg=t["accent"], font=("Segoe UI", 8, "bold"), padx=6, pady=2)
        self.lbl_kat.pack(side="left")

        self.btn_fav_liste = tk.Button(
            self.kat_frame, text=f"★ {len(self.veri.get('favoriler', []))}",
            bg=t["btn_bg"], fg=t["warn"], bd=0, font=("Segoe UI", 8, "bold"),
            padx=6, pady=2, command=self.favoriler_penceresi_ac, cursor="hand2"
        )
        self.btn_fav_liste.pack(side="right", padx=(4, 0))

        kategoriler = ["Tümü", "İngilizce", "Genel Kültür", "Tarih", "KPSS"]
        self.kat_var = tk.StringVar(value=self.secili_kategori)
        self.opt_kat = tk.OptionMenu(self.kat_frame, self.kat_var, *kategoriler, command=self.kategori_degis)
        self.opt_kat.config(bg=t["bg"], fg=t["sub"], bd=0, highlightthickness=0, font=("Segoe UI", 8))
        self.opt_kat["menu"].config(bg=t["bar"], fg=t["fg"])
        self.opt_kat.pack(side="right")

        # İçerik Alanı
        self.icerik_frame = tk.Frame(self.ana_frame, bg=t["bg"])
        self.icerik_frame.pack(fill="both", expand=True, padx=12, pady=6)

        self.lbl_metin = tk.Label(self.icerik_frame, text="Başlatılıyor...", bg=t["bg"], fg=t["fg"], font=("Segoe UI", 9), wraplength=335, justify="left")
        self.lbl_metin.pack(anchor="w", pady=4)

        self.quiz_frame = tk.Frame(self.icerik_frame, bg=t["bg"])

        # Alt Buton Bar
        self.alt_bar = tk.Frame(self.ana_frame, bg=t["bg"])
        self.alt_bar.pack(fill="x", padx=10, pady=(0, 8))

        self.btn_test = tk.Button(
            self.alt_bar, text="🎯 Test", bg=t["ok"], fg=t["bar_fg"], bd=0,
            font=("Segoe UI", 8, "bold"), padx=6, pady=4,
            command=self.test_modu_degis, cursor="hand2"
        )
        self.btn_test.pack(side="left")

        self.btn_detay = tk.Button(self.alt_bar, text="💡", bg=t["warn"], fg=t["bar_fg"], bd=0, font=("Segoe UI", 8, "bold"), padx=6, pady=4, command=self.detayli_anlat, cursor="hand2")
        self.btn_detay.pack(side="left", padx=(3, 0))

        self.btn_ses = tk.Button(self.alt_bar, text="🔊", bg=t["btn_bg"], fg=t["fg"], bd=0, font=("Segoe UI", 8), padx=6, pady=4, command=self.sesli_oku, cursor="hand2")
        self.btn_ses.pack(side="left", padx=(3, 0))

        self.btn_fav = tk.Button(self.alt_bar, text="☆", bg=t["btn_bg"], fg=t["warn"], bd=0, font=("Segoe UI", 9, "bold"), padx=6, pady=3, command=self.favori_degis, cursor="hand2")
        self.btn_fav.pack(side="left", padx=(3, 0))

        self.grip = tk.Label(self.alt_bar, text="◢", bg=t["bg"], fg=t["sub"], font=("Segoe UI", 9), cursor="size_nw_se")
        self.grip.pack(side="right", padx=(4, 0))
        self.grip.bind("<Button-1>", self.boyut_basla)
        self.grip.bind("<B1-Motion>", self.boyut_hareket)

        self.btn_duraklat = tk.Button(self.alt_bar, text="⏸", bg=t["btn_bg"], fg=t["fg"], bd=0, font=("Segoe UI", 9), padx=6, pady=3, command=self.duraklat_degis, cursor="hand2")
        self.btn_duraklat.pack(side="right", padx=(3, 0))

        self.btn_sonraki = tk.Button(self.alt_bar, text="⏭", bg=t["accent"], fg=t["bar_fg"], bd=0, font=("Segoe UI", 8, "bold"), padx=6, pady=4, command=self.ileri_git, cursor="hand2")
        self.btn_sonraki.pack(side="right", padx=(3, 0))

        self.btn_onceki = tk.Button(self.alt_bar, text="◀", bg=t["btn_bg"], fg=t["fg"], bd=0, font=("Segoe UI", 8, "bold"), padx=6, pady=4, command=self.geri_git, cursor="hand2")
        self.btn_onceki.pack(side="right")

        self.stat_guncelle()

    def test_modu_degis(self):
        self.test_modu_aktif = not self.test_modu_aktif
        if self.test_modu_aktif:
            self.btn_test.config(text="📖 Bilgi", bg=self.tema["accent"])
            if self.aktif_bilgi and not self.quiz_ekranda:
                self.quiz_goster()
        else:
            self.btn_test.config(text="🎯 Test", bg=self.tema["ok"])
            if self.aktif_bilgi:
                self.bilgi_ekrana_bas(self.aktif_bilgi, xp_ver=False, gecmise_ekle=False)

    def favoriler_penceresi_ac(self):
        t = self.tema
        win = tk.Toplevel(self.root)
        win.title("KöşeAI — Favorilerim")
        win.configure(bg=t["bg"])
        win.attributes("-topmost", True)
        win.geometry("380x420")

        tk.Label(win, text="★ Favori Bilgilerin", bg=t["bar"], fg=t["warn"], font=("Segoe UI", 10, "bold"), pady=8).pack(fill="x")

        liste_frame = tk.Frame(win, bg=t["bg"])
        liste_frame.pack(fill="both", expand=True, padx=10, pady=10)

        def yenile():
            for w in liste_frame.winfo_children():
                w.destroy()
            favlar = self.veri.get("favoriler", [])
            self.btn_fav_liste.config(text=f"★ {len(favlar)}")
            if not favlar:
                tk.Label(liste_frame, text="Henüz favori eklemedin.\nBeğendiğin kartlarda ☆ butonuna basabilirsin.", bg=t["bg"], fg=t["sub"], font=("Segoe UI", 9), justify="center").pack(pady=40)
                return

            for idx, item in enumerate(favlar):
                kart = tk.Frame(liste_frame, bg=t["bar"], padx=8, pady=6)
                kart.pack(fill="x", pady=3)
                lbl = tk.Label(
                    kart, text=f"[{item.get('kategori', '')}] {item.get('metin', '')}",
                    bg=t["bar"], fg=t["fg"], font=("Segoe UI", 8),
                    wraplength=270, justify="left", cursor="hand2"
                )
                lbl.pack(side="left", fill="x", expand=True)

                def ac(sec=item):
                    self.bilgi_ekrana_bas(dict(sec), xp_ver=False, gecmise_ekle=True)
                    win.destroy()

                def sil(i=idx):
                    self.veri["favoriler"].pop(i)
                    self.ilerleme_kaydet()
                    self.btn_fav.config(text="★" if self.favori_mi(self.aktif_bilgi) else "☆")
                    yenile()

                lbl.bind("<Button-1>", lambda e, sec=item: ac(sec))
                tk.Button(kart, text="Aç", bg=t["accent"], fg=t["bar_fg"], bd=0, font=("Segoe UI", 7, "bold"), padx=6, pady=2, command=ac, cursor="hand2").pack(side="right", padx=(4, 0))
                tk.Button(kart, text="✕", bg=t["err"], fg=t["bar_fg"], bd=0, font=("Segoe UI", 7, "bold"), padx=5, pady=2, command=sil, cursor="hand2").pack(side="right")

        yenile()

    def tema_uygula(self):
        self.tema = TEMALAR.get(self.cfg.get("tema", "Koyu"), TEMALAR["Koyu"])
        self.ana_frame.destroy()
        self.mini_btn.destroy()
        self.root.configure(bg=self.tema["bg"])
        self.arayuz_kur()
        if self.aktif_bilgi:
            self.bilgi_ekrana_bas(self.aktif_bilgi, xp_ver=False, gecmise_ekle=False)

    def favori_mi(self, bilgi):
        if not bilgi:
            return False
        return any(f.get("metin") == bilgi.get("metin") for f in self.veri.get("favoriler", []))

    def favori_degis(self):
        if not self.aktif_bilgi:
            return
        favlar = self.veri.setdefault("favoriler", [])
        if self.favori_mi(self.aktif_bilgi):
            self.veri["favoriler"] = [f for f in favlar if f.get("metin") != self.aktif_bilgi.get("metin")]
            self.btn_fav.config(text="☆")
        else:
            favlar.append(dict(self.aktif_bilgi))
            self.btn_fav.config(text="★")
        self.btn_fav_liste.config(text=f"★ {len(self.veri['favoriler'])}")
        self.ilerleme_kaydet()

    def sesli_oku(self):
        if self.aktif_bilgi:
            sesli_oku_windows(self.lbl_metin.cget("text"))

    def simge_modu_degis(self):
        self.kucuk_mod = not self.kucuk_mod
        x, y = self.root.winfo_x(), self.root.winfo_y()
        if self.kucuk_mod:
            self.ana_frame.pack_forget()
            self.mini_btn.pack(fill="both", expand=True)
            self.root.geometry(f"110x36+{x}+{y}")
        else:
            self.mini_btn.pack_forget()
            self.ana_frame.pack(fill="both", expand=True)
            self.root.geometry(f"{self.genislik}x{self.yukseklik}+{x}+{y}")

    def boyut_basla(self, event):
        self._rx, self._ry = event.x_root, event.y_root
        self._bw, self._bh = self.root.winfo_width(), self.root.winfo_height()

    def boyut_hareket(self, event):
        yeni_g = max(315, self._bw + (event.x_root - self._rx))
        yeni_y = max(300, self._bh + (event.y_root - self._ry))
        self.genislik, self.yukseklik = yeni_g, yeni_y
        self.root.geometry(f"{yeni_g}x{yeni_y}")
        self.lbl_metin.config(wraplength=yeni_g - 30)
        self.stat_guncelle()

    def ayarlar_ac(self):
        t = self.tema
        win = tk.Toplevel(self.root)
        win.title("KöşeAI Ayarlar")
        win.configure(bg=t["bar"])
        win.attributes("-topmost", True)
        win.geometry("360x410")
        win.resizable(False, False)

        tk.Label(win, text="Yapay Zeka Sağlayıcısı:", bg=t["bar"], fg=t["fg"], font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=14, pady=(10, 2))
        prov_var = tk.StringVar(value=self.cfg.get("provider", "Gemini"))
        frm_opt = tk.Frame(win, bg=t["bar"])
        frm_opt.pack(fill="x", padx=14)

        tk.Label(win, text="API Key (Ollama için boş bırakabilirsiniz):", bg=t["bar"], fg=t["fg"], font=("Segoe UI", 8)).pack(anchor="w", padx=14, pady=(6, 2))
        ent_key = tk.Entry(win, show="*", bg=t["btn_bg"], fg=t["fg"], insertbackground=t["fg"], bd=0)
        ent_key.insert(0, self.cfg.get("api_key", ""))
        ent_key.pack(fill="x", padx=14, ipady=4)

        tk.Label(win, text="Model Adı:", bg=t["bar"], fg=t["fg"], font=("Segoe UI", 8)).pack(anchor="w", padx=14, pady=(6, 2))
        ent_model = tk.Entry(win, bg=t["btn_bg"], fg=t["fg"], insertbackground=t["fg"], bd=0)
        ent_model.insert(0, self.cfg.get("model", ""))
        ent_model.pack(fill="x", padx=14, ipady=4)

        tk.Label(win, text="Base URL:", bg=t["bar"], fg=t["fg"], font=("Segoe UI", 8)).pack(anchor="w", padx=14, pady=(6, 2))
        ent_url = tk.Entry(win, bg=t["btn_bg"], fg=t["fg"], insertbackground=t["fg"], bd=0)
        ent_url.insert(0, self.cfg.get("base_url", ""))
        ent_url.pack(fill="x", padx=14, ipady=4)

        tk.Label(win, text="Tema:", bg=t["bar"], fg=t["fg"], font=("Segoe UI", 8)).pack(anchor="w", padx=14, pady=(8, 2))
        tema_var = tk.StringVar(value=self.cfg.get("tema", "Koyu"))
        opt_tema = tk.OptionMenu(win, tema_var, "Koyu", "Açık")
        opt_tema.config(bg=t["btn_bg"], fg=t["fg"], bd=0, highlightthickness=0)
        opt_tema["menu"].config(bg=t["bar"], fg=t["fg"])
        opt_tema.pack(fill="x", padx=14)

        tk.Label(win, text="Saydamlık (Arka Plan Görünürlüğü):", bg=t["bar"], fg=t["fg"], font=("Segoe UI", 8)).pack(anchor="w", padx=14, pady=(8, 0))
        scale_alpha = tk.Scale(
            win, from_=0.40, to=1.00, resolution=0.05, orient="horizontal",
            bg=t["bar"], fg=t["fg"], highlightthickness=0, troughcolor=t["btn_bg"],
            command=lambda v: self.root.attributes("-alpha", float(v))
        )
        scale_alpha.set(float(self.cfg.get("alpha", 0.80)))
        scale_alpha.pack(fill="x", padx=14)

        def prov_degisti(secim):
            ent_model.delete(0, tk.END)
            ent_model.insert(0, SAGLAYICILAR[secim]["model"])
            ent_url.delete(0, tk.END)
            ent_url.insert(0, SAGLAYICILAR[secim]["base_url"])

        opt = tk.OptionMenu(frm_opt, prov_var, *SAGLAYICILAR.keys(), command=prov_degisti)
        opt.config(bg=t["btn_bg"], fg=t["fg"], bd=0, highlightthickness=0)
        opt["menu"].config(bg=t["bar"], fg=t["fg"])
        opt.pack(fill="x")

        def kaydet():
            eski_tema = self.cfg.get("tema", "Koyu")
            self.cfg = {
                "provider": prov_var.get(),
                "api_key": ent_key.get().strip(),
                "model": ent_model.get().strip(),
                "base_url": ent_url.get().strip(),
                "sure_saniye": self.cfg.get("sure_saniye", 45),
                "alpha": float(scale_alpha.get()),
                "tema": tema_var.get(),
                "gunluk_hedef": self.cfg.get("gunluk_hedef", 5),
            }
            config_kaydet(self.cfg)
            self.root.attributes("-alpha", self.cfg["alpha"])
            win.destroy()
            if eski_tema != self.cfg["tema"]:
                self.tema_uygula()
            messagebox.showinfo("KöşeAI", "Ayarlar kaydedildi!")
            self.yeni_bilgi_getir(xp_ver=False)

        tk.Button(win, text="Kaydet", bg=t["ok"], fg=t["bar_fg"], bd=0, font=("Segoe UI", 9, "bold"), pady=6, command=kaydet, cursor="hand2").pack(fill="x", padx=14, pady=12)

    def stat_guncelle(self):
        hedef = self.cfg.get("gunluk_hedef", 5)
        okunan = self.veri.get("bugun_okunan", 0)
        self.lbl_stat.config(text=f"Lv.{self.seviye_hesapla()}  |  {self.veri['xp']} XP  |  🔥 {self.veri['seri']}")
        self.lbl_hedef.config(text=f"Hedef {min(okunan, hedef)}/{hedef}")
        self.bar_canvas.update_idletasks()
        cw = max(1, self.bar_canvas.winfo_width())
        oran = min(1.0, okunan / max(1, hedef))
        self.bar_canvas.coords(self.bar_rect, 0, 0, int(cw * oran), 6)

    def kategori_degis(self, secim):
        self.secili_kategori = secim
        self.yeni_bilgi_getir(xp_ver=False)

    def geri_git(self):
        if self.gecmis_idx > 0:
            self.gecmis_idx -= 1
            self.bilgi_ekrana_bas(self.gecmis[self.gecmis_idx], xp_ver=False, gecmise_ekle=False)

    def ileri_git(self):
        if self.gecmis_idx < len(self.gecmis) - 1:
            self.gecmis_idx += 1
            self.bilgi_ekrana_bas(self.gecmis[self.gecmis_idx], xp_ver=False, gecmise_ekle=False)
        else:
            self.yeni_bilgi_getir(xp_ver=not self.test_modu_aktif)

    def detayli_anlat(self):
        if not self.aktif_bilgi or self.yukleniyor:
            return
        if self.zamanlayici:
            self.root.after_cancel(self.zamanlayici)

        if self.aktif_bilgi.get("detay"):
            self.lbl_metin.config(text=f"💡 Detaylı Anlatım:\n{self.aktif_bilgi['detay']}", fg=self.tema["warn"])
            return

        self.yukleniyor = True
        self.lbl_metin.config(text="💡 Detaylı açıklama hazırlanıyor...", fg=self.tema["sub"])
        metin = self.aktif_bilgi["metin"]
        soru = self.aktif_bilgi.get("soru", "")

        def arka_plan():
            aciklama = None
            try:
                prompt = f"Şu bilgiyi ve soruyu hiç bilmeyen birine çok sade, örnekli ve en fazla 3 kısa cümleyle Türkçe anlat:\nBilgi: {metin}\nSoru: {soru}"
                aciklama = ai_istek_gonder(self.cfg, prompt, json_modu=False)
            except Exception:
                aciklama = None
            if not aciklama:
                aciklama = "Bu konu için şu an çevrimiçi açıklama alınamadı. Ayarlar'dan (⚙) bir API anahtarı ekleyerek detaylı anlatım alabilirsin."
            self.aktif_bilgi["detay"] = aciklama.strip()
            self.root.after(0, self._detay_goster)

        threading.Thread(target=arka_plan, daemon=True).start()

    def _detay_goster(self):
        self.yukleniyor = False
        self.lbl_metin.config(text=f"💡 Detaylı Anlatım:\n{self.aktif_bilgi['detay']}", fg=self.tema["warn"])

    def yeni_bilgi_getir(self, xp_ver=True):
        if self.yukleniyor:
            return
        if self.zamanlayici:
            self.root.after_cancel(self.zamanlayici)

        self.yukleniyor = True
        self.btn_sonraki.config(state="disabled")
        yuk_yazi = "🎯 Yeni soru hazırlanıyor..." if self.test_modu_aktif else "✨ Bilgi hazırlanıyor..."
        self.lbl_metin.config(text=yuk_yazi, fg=self.tema["sub"])
        for w in self.quiz_frame.winfo_children():
            w.destroy()
        self.quiz_frame.pack_forget()

        def arka_plan():
            sonuc = None
            try:
                sonuc = ai_bilgi_uret(self.cfg, self.secili_kategori, self.son_konular)
            except Exception:
                sonuc = None
            if not sonuc:
                liste = YEDEK_BILGILER if self.secili_kategori == "Tümü" else [b for b in YEDEK_BILGILER if b["kategori"] == self.secili_kategori]
                sonuc = dict(random.choice(liste if liste else YEDEK_BILGILER))
                sonuc["kategori"] = f"{sonuc['kategori']} (Yerel)"
            self.root.after(0, lambda: self.bilgi_ekrana_bas(sonuc, xp_ver, True))

        threading.Thread(target=arka_plan, daemon=True).start()

    def bilgi_ekrana_bas(self, secim, xp_ver, gecmise_ekle=True):
        self.yukleniyor = False
        self.aktif_bilgi = secim
        self.quiz_ekranda = False
        if gecmise_ekle:
            self.gecmis.append(secim)
            self.gecmis_idx = len(self.gecmis) - 1
            self.son_konular.append(secim["metin"][:40])

        for w in self.quiz_frame.winfo_children():
            w.destroy()
        self.quiz_frame.pack_forget()

        self.lbl_kat.config(text=secim["kategori"].upper())
        self.btn_sonraki.config(state="normal")
        self.btn_onceki.config(state="normal" if self.gecmis_idx > 0 else "disabled")
        self.btn_fav.config(text="★" if self.favori_mi(secim) else "☆")

        if xp_ver:
            self.veri["xp"] += 10
            self.veri["bugun_okunan"] += 1
            if self.veri["bugun_okunan"] == self.cfg.get("gunluk_hedef", 5):
                self.veri["seri"] += 1
            self.ilerleme_kaydet()
            self.stat_guncelle()

        if self.test_modu_aktif:
            self.quiz_goster()
        else:
            self.lbl_metin.config(text=secim["metin"], fg=self.tema["fg"])
            sure_ms = self.cfg.get("sure_saniye", 45) * 1000
            if not self.duraklatildi:
                self.zamanlayici = self.root.after(sure_ms, lambda: self.yeni_bilgi_getir(xp_ver=True))

    def quiz_goster(self):
        if not self.aktif_bilgi:
            return
        self.quiz_ekranda = True
        if self.zamanlayici:
            self.root.after_cancel(self.zamanlayici)
        for w in self.quiz_frame.winfo_children():
            w.destroy()
        self.lbl_metin.config(text=self.aktif_bilgi["soru"], fg=self.tema["warn"])
        secenekler = list(self.aktif_bilgi["secenekler"])
        random.shuffle(secenekler)
        for s in secenekler:
            tk.Button(
                self.quiz_frame, text=s, bg=self.tema["btn_bg"], fg=self.tema["fg"], bd=0,
                font=("Segoe UI", 8, "bold"), anchor="w", padx=8, pady=4,
                command=lambda sec=s: self.cevap_kontrol(sec), cursor="hand2"
            ).pack(fill="x", pady=2)
        self.quiz_frame.pack(fill="x", pady=2)

    def cevap_kontrol(self, secilen):
        dogru = self.aktif_bilgi["cevap"]
        for w in self.quiz_frame.winfo_children():
            w.config(state="disabled")
        if secilen == dogru:
            self.lbl_metin.config(text=f"✅ Doğru! +25 XP\nCevap: {dogru}", fg=self.tema["ok"])
            self.veri["xp"] += 25
            self.veri["bugun_okunan"] += 1
            if self.veri["bugun_okunan"] == self.cfg.get("gunluk_hedef", 5):
                self.veri["seri"] += 1
            self.ilerleme_kaydet()
            self.stat_guncelle()
        else:
            self.lbl_metin.config(text=f"❌ Yanlış! Doğru cevap:\n{dogru}", fg=self.tema["err"])
        if not self.duraklatildi:
            self.zamanlayici = self.root.after(2500, lambda: self.yeni_bilgi_getir(xp_ver=False))

    def duraklat_degis(self):
        self.duraklatildi = not self.duraklatildi
        if self.duraklatildi:
            self.btn_duraklat.config(text="▶")
            if self.zamanlayici:
                self.root.after_cancel(self.zamanlayici)
        else:
            self.btn_duraklat.config(text="⏸")
            if not self.test_modu_aktif:
                sure_ms = self.cfg.get("sure_saniye", 45) * 1000
                self.zamanlayici = self.root.after(sure_ms, lambda: self.yeni_bilgi_getir(xp_ver=True))

    def surukle_basla(self, event):
        self._x, self._y = event.x, event.y

    def surukle_hareket(self, event):
        x = self.root.winfo_x() + (event.x - self._x)
        y = self.root.winfo_y() + (event.y - self._y)
        self.root.geometry(f"+{x}+{y}")


if __name__ == "__main__":
    root = tk.Tk()
    app = KoseAI(root)
    root.mainloop()
