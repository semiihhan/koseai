// KöşeAI — iOS Widget + Dokunulabilir Tam Ekran Uygulama (Scriptable)
// GitHub üzerinden otomatik çekilir ve güncellenir.

const BILGILER = [
  { id: 1, kategori: "Tarih", metin: "İstanbul'un fethi 29 Mayıs 1453 yılında Fatih Sultan Mehmet tarafından gerçekleştirilmiştir." },
  { id: 2, kategori: "Tarih", metin: "Malazgirt Meydan Muharebesi 1071 yılında Büyük Selçuklu ile Bizans arasında yapılmıştır." },
  { id: 3, kategori: "Tarih", metin: "Türkiye Cumhuriyeti 29 Ekim 1923 tarihinde ilan edilmiştir." },
  { id: 4, kategori: "İngilizce", metin: "Resilient (sıfat): Zorluklara karşı dayanıklı, çabuk toparlanan." },
  { id: 5, kategori: "İngilizce", metin: "Inevitable (sıfat): Kaçınılmaz, önlenemez." },
  { id: 6, kategori: "İngilizce", metin: "Crucial (sıfat): Çok önemli, kritik, hayati." },
  { id: 7, kategori: "Genel Kültür", metin: "Dünyanın en derin noktası Mariana Çukuru'dur (~10.994 m)." },
  { id: 8, kategori: "Genel Kültür", metin: "Işık saniyede yaklaşık 300.000 km hızla hareket eder." },
  { id: 9, kategori: "KPSS", metin: "1982 Anayasası'na göre TBMM milletvekili sayısı 600'dür." },
  { id: 10, kategori: "KPSS", metin: "Türkiye'nin en uzun kara sınırı Suriye iledir (~911 km)." }
];

function rastgeleSec(liste) {
  return liste[Math.floor(Math.random() * liste.length)];
}

async function createWidget() {
  const widget = new ListWidget();
  const bgGradient = new LinearGradient();
  bgGradient.locations = [0, 1];
  bgGradient.colors = [new Color("#181825"), new Color("#11111b")];
  widget.backgroundGradient = bgGradient;
  widget.setPadding(14, 16, 14, 16);

  const secim = rastgeleSec(BILGILER);

  const header = widget.addStack();
  header.centerAlignContent();

  const badge = header.addText("✦ KÖŞE AI");
  badge.font = Font.boldSystemFont(10);
  badge.textColor = new Color("#89b4fa");

  header.addSpacer();

  const kat = header.addText(secim.kategori.toUpperCase());
  kat.font = Font.mediumSystemFont(9);
  kat.textColor = new Color("#a6adc8");

  widget.addSpacer(8);

  const body = widget.addText(secim.metin);
  body.font = Font.systemFont(13);
  body.textColor = new Color("#cdd6f4");
  body.minimumScaleFactor = 0.75;

  widget.addSpacer();

  const footer = widget.addText("Dokun: Aç / Yeni Bilgi ✨");
  footer.font = Font.systemFont(9);
  footer.textColor = new Color("#585b70");

  return widget;
}

async function acTamEkranUygulama() {
  const dataJson = JSON.stringify(BILGILER);
  const html = `
  <!DOCTYPE html>
  <html lang="tr">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <style>
      * { box-sizing: border-box; font-family: -apple-system, BlinkMacSystemFont, sans-serif; }
      body {
        margin: 0; padding: 20px; min-height: 100vh;
        background: linear-gradient(160deg, #181825 0%, #11111b 100%);
        color: #cdd6f4; display: flex; flex-direction: column;
      }
      .top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; }
      .brand { font-size: 15px; font-weight: 800; color: #89b4fa; letter-spacing: 0.5px; }
      .chips { display: flex; gap: 8px; overflow-x: auto; padding-bottom: 10px; margin-bottom: 12px; }
      .chip {
        background: #313244; color: #cdd6f4; border: none; border-radius: 20px;
        padding: 7px 14px; font-size: 12px; font-weight: 600; white-space: nowrap;
      }
      .chip.active { background: #89b4fa; color: #11111b; }
      .card {
        background: #1e1e2e; border: 1px solid #313244; border-radius: 20px;
        padding: 24px; flex: 1; display: flex; flex-direction: column; justify-content: center;
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
      }
      .kat {
        font-size: 11px; font-weight: 700; color: #f9e2af;
        text-transform: uppercase; letter-spacing: 1px; margin-bottom: 12px;
      }
      .metin { font-size: 20px; line-height: 1.5; font-weight: 500; }
      .actions { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 18px; }
      .btn {
        border: none; border-radius: 14px; padding: 14px; font-size: 14px;
        font-weight: 700; cursor: pointer;
      }
      .btn-primary { background: #89b4fa; color: #11111b; grid-column: span 2; }
      .btn-sec { background: #313244; color: #cdd6f4; }
      .toast {
        text-align: center; font-size: 12px; color: #a6e3a1;
        height: 18px; margin-top: 10px; font-weight: 600;
      }
    </style>
  </head>
  <body>
    <div class="top">
      <div class="brand">✦ KÖŞE AI</div>
      <div id="sayac" style="font-size:12px;color:#a6adc8;"></div>
    </div>

    <div class="chips" id="chips"></div>

    <div class="card">
      <div class="kat" id="kat"></div>
      <div class="metin" id="metin"></div>
    </div>

    <div class="actions">
      <button class="btn btn-primary" onclick="yeniBilgi()">🎲 Yeni Bilgi Getir</button>
      <button class="btn btn-sec" onclick="kopyala()">📋 Kopyala</button>
      <button class="btn btn-sec" id="favBtn" onclick="favoriDegistir()">☆ Favori</button>
    </div>
    <div class="toast" id="toast"></div>

    <script>
      const BILGILER = ${dataJson};
      const kategoriler = ["Tümü", "Favoriler", ...new Set(BILGILER.map(b => b.kategori))];
      let aktifKat = "Tümü";
      let suanki = null;
      let favoriler = JSON.parse(localStorage.getItem("koseai_fav") || "[]");

      function toast(msj) {
        const el = document.getElementById("toast");
        el.innerText = msj;
        setTimeout(() => { if (el.innerText === msj) el.innerText = ""; }, 1800);
      }

      function renderChips() {
        const box = document.getElementById("chips");
        box.innerHTML = "";
        kategoriler.forEach(k => {
          const btn = document.createElement("button");
          btn.className = "chip" + (k === aktifKat ? " active" : "");
          btn.innerText = k;
          btn.onclick = () => { aktifKat = k; renderChips(); yeniBilgi(); };
          box.appendChild(btn);
        });
      }

      function getListe() {
        if (aktifKat === "Tümü") return BILGILER;
        if (aktifKat === "Favoriler") return BILGILER.filter(b => favoriler.includes(b.id));
        return BILGILER.filter(b => b.kategori === aktifKat);
      }

      function yeniBilgi() {
        const liste = getListe();
        if (liste.length === 0) {
          document.getElementById("kat").innerText = "BİLGİ YOK";
          document.getElementById("metin").innerText = "Bu kategoride henüz kayıtlı bilgi yok.";
          document.getElementById("sayac").innerText = "0 bilgi";
          return;
        }
        let secim = liste[Math.floor(Math.random() * liste.length)];
        if (liste.length > 1 && suanki && secim.id === suanki.id) {
          secim = liste[(liste.indexOf(secim) + 1) % liste.length];
        }
        suanki = secim;
        document.getElementById("kat").innerText = suanki.kategori;
        document.getElementById("metin").innerText = suanki.metin;
        document.getElementById("sayac").innerText = liste.length + " bilgi";
        updateFavBtn();
      }

      function updateFavBtn() {
        const btn = document.getElementById("favBtn");
        if (suanki && favoriler.includes(suanki.id)) {
          btn.innerText = "★ Favoride";
          btn.style.color = "#f9e2af";
        } else {
          btn.innerText = "☆ Favori";
          btn.style.color = "#cdd6f4";
        }
      }

      function favoriDegistir() {
        if (!suanki) return;
        const idx = favoriler.indexOf(suanki.id);
        if (idx >= 0) { favoriler.splice(idx, 1); toast("Favorilerden çıkarıldı"); }
        else { favoriler.push(suanki.id); toast("Favorilere eklendi ★"); }
        localStorage.setItem("koseai_fav", JSON.stringify(favoriler));
        updateFavBtn();
      }

      function kopyala() {
        if (!suanki) return;
        navigator.clipboard.writeText(suanki.metin).then(() => toast("Panoya kopyalandı!"));
      }

      renderChips();
      yeniBilgi();
    </script>
  </body>
  </html>
  `;

  const wv = new WebView();
  await wv.loadHTML(html);
  await wv.present(true); // Tam ekran aç
}

if (config.runsInWidget) {
  const widget = await createWidget();
  Script.setWidget(widget);
} else {
  await acTamEkranUygulama();
}
Script.complete();
