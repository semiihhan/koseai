// KöşeAI — iOS Ana Ekran Widget'ı (Scriptable)
// Bu dosya GitHub üzerinden otomatik olarak çekilir ve güncellenir.

const YEDEK_BILGILER = [
  { kategori: "Tarih", metin: "İstanbul'un fethi 29 Mayıs 1453 yılında Fatih Sultan Mehmet tarafından gerçekleştirilmiştir." },
  { kategori: "Tarih", metin: "Malazgirt Meydan Muharebesi 1071 yılında Büyük Selçuklu ile Bizans arasında yapılmıştır." },
  { kategori: "Tarih", metin: "Türkiye Cumhuriyeti 29 Ekim 1923 tarihinde ilan edilmiştir." },
  { kategori: "İngilizce", metin: "Resilient (sıfat): Zorluklara karşı dayanıklı, çabuk toparlanan." },
  { kategori: "İngilizce", metin: "Inevitable (sıfat): Kaçınılmaz, önlenemez." },
  { kategori: "İngilizce", metin: "Crucial (sıfat): Çok önemli, kritik, hayati." },
  { kategori: "Genel Kültür", metin: "Dünyanın en derin noktası Mariana Çukuru'dur (~10.994 m)." },
  { kategori: "Genel Kültür", metin: "Işık saniyede yaklaşık 300.000 km hızla hareket eder." },
  { kategori: "KPSS", metin: "1982 Anayasası'na göre TBMM milletvekili sayısı 600'dür." },
  { kategori: "KPSS", metin: "Türkiye'nin en uzun kara sınırı Suriye iledir (~911 km)." }
];

async function createWidget() {
  const widget = new ListWidget();
  
  // Şık koyu tema arka planı (Takvim widget'ı gibi)
  const bgGradient = new LinearGradient();
  bgGradient.locations = [0, 1];
  bgGradient.colors = [new Color("#181825"), new Color("#11111b")];
  widget.backgroundGradient = bgGradient;
  widget.setPadding(14, 16, 14, 16);

  // Rastgele bilgi seç
  const secim = YEDEK_BILGILER[Math.floor(Math.random() * YEDEK_BILGILER.length)];

  // Üst başlık satırı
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

  // Ana bilgi metni
  const body = widget.addText(secim.metin);
  body.font = Font.systemFont(13);
  body.textColor = new Color("#cdd6f4");
  body.minimumScaleFactor = 0.75;

  widget.addSpacer();

  // Alt tarih / yenileme bilgisi
  const footer = widget.addText("Her yenilemede yeni bilgi ✨");
  footer.font = Font.systemFont(9);
  footer.textColor = new Color("#585b70");

  return widget;
}

const widget = await createWidget();
if (config.runsInWidget) {
  Script.setWidget(widget);
} else {
  await widget.presentMedium(); // Uygulama içinde önizleme
}
Script.complete();
