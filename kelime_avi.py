import random
import tkinter as tk

HARF_PUANLARI = {
    "A": 1, "E": 1, "I": 1, "İ": 1, "O": 1, "Ö": 1, "U": 1, "Ü": 1,
    "K": 2, "L": 2, "R": 2, "S": 2, "T": 2, "N": 2,
    "B": 3, "D": 3, "M": 3, "Y": 3, "C": 3, "Ç": 3,
    "G": 4, "P": 4, "Ş": 4, "Z": 4,
    "F": 5, "H": 5, "V": 5, "Ğ": 7, "J": 8
}

HARF_HAVUZ_AGIRLIGI = (
    "AAAAAAAAEEEEEEIIIIİİİOOOÖÖUUUÜÜ"
    "KKKLLLPRRRSSSTTTNNN"
    "BBDDMMYYYCCCÇÇ"
    "GGPPŞŞZZFFHHVVĞJ"
)

SOZLUK = {
    "AN", "ANA", "ANİ", "AR", "ARA", "ART", "AS", "AT", "AY",
    "BAR", "BEL", "BİR", "BİZ", "BOL", "BUR",
    "CAM", "CAN", "CAR", "CİLA", "CİN",
    "ÇAL", "ÇAM", "ÇAR", "ÇEK", "ÇİL", "ÇİN",
    "DAL", "DAR", "DEM", "DER", "DİL", "DİZ", "DOR",
    "EL", "ELA", "EM", "ER", "ET", "EV",
    "FİLM", "FİN", "FİT",
    "GEL", "GEN", "GEZ", "GİZ", "GÖL", "GÖZ", "GÜL", "GÜN",
    "HAL", "HAN", "HAR", "HAS", "HAT", "HIZ",
    "İL", "İLA", "İLE", "İLK", "İN", "İS", "İŞ", "İYİ",
    "KAL", "KALE", "KAN", "KAR", "KARA", "KARE", "KAS", "KAT", "KAY", "KAZ",
    "KEL", "KEM", "KENT", "KER", "KES", "KIL", "KİM", "KİN", "KİR", "KİŞ",
    "KOD", "KOL", "KOLA", "KOM", "KOR", "KOT", "KOY", "KUL", "KUM", "KUR",
    "LAL", "LALE", "LAM", "LAN", "LAR", "LİG", "LİM", "LİRA",
    "MAL", "MASA", "MAS", "MAT", "MERT", "MİL", "MİNE", "MOR", "MUM",
    "NAR", "NAS", "NE", "NER", "NET", "NOT", "NUR",
    "OL", "OLA", "ON", "ONA", "OR", "ORA", "OY", "OYUN",
    "ÖL", "ÖN", "ÖR", "ÖZ",
    "PAK", "PAL", "PAS", "PAT", "PAY", "PİL", "PİN", "PİS", "PİY", "POL",
    "RAY", "RENK", "RİSK", "ROL", "ROM", "RUH",
    "SAÇ", "SAĞ", "SAH", "SAK", "SAL", "SAN", "SAP", "SAR", "SAT", "SAY",
    "SEL", "SEN", "SER", "SERA", "SES", "SET", "SEV", "SEY",
    "SIR", "SIRA", "SİS", "SİZ", "SOĞ", "SOL", "SON", "SOR", "SOY",
    "SÖZ", "SU", "SUL", "SUN", "SUR", "SÜR", "SÜRE", "SÜT",
    "ŞAH", "ŞAL", "ŞAN", "ŞAP", "ŞAR", "ŞEK", "ŞEN", "ŞER", "ŞEY", "ŞIK", "ŞİİR",
    "TAR", "TARA", "TAS", "TAŞ", "TAT", "TAY", "TEĞ", "TEK", "TEL", "TEM",
    "TER", "TERS", "TEZ", "TİP", "TİZ", "TOP", "TOZ", "TUR", "TUZ",
    "UÇ", "UĞUR", "UL", "UM", "UN", "UR", "USTA", "UY", "UZ",
    "ÜÇ", "ÜLKE", "ÜN", "ÜRÜN", "ÜST",
    "VAK", "VAL", "VAN", "VAR", "VER", "VERİ", "VİDA",
    "YAĞ", "YAKA", "YAL", "YAN", "YAP", "YAR", "YARA", "YAS", "YAŞ", "YAT",
    "YAY", "YAZ", "YED", "YEL", "YEM", "YEN", "YER", "YEŞ", "YET", "YIL",
    "YİN", "YİNE", "YİT", "YOK", "YOL", "YÖN", "YURT", "YÜZ",
    "ZAM", "ZAR", "ZAT", "ZEK", "ZEM", "ZER", "ZEVK", "ZİL", "ZOR",
    "KELİME", "STRATEJİ", "ANALİZ", "PROGRAM"
}


# Renk Paleti
BG_ANA = "#0F172A"
BG_KART = "#1E293B"
BG_TAS = "#F8FAFC"
BG_TAS_HOVER = "#E2E8F0"
RENK_BASLIK = "#F8FAFC"
RENK_ALT_METIN = "#94A3B8"
RENK_VURGU = "#38BDF8"
RENK_BASARI = "#34D399"
RENK_HATA = "#FB7185"
RENK_IPUCU = "#FBBF24"


def havuz_olustur(adet: int = 8) -> list[str]:
    return [random.choice(HARF_HAVUZ_AGIRLIGI) for _ in range(adet)]


def kelime_gecerli_mi(kelime: str, havuz: list[str], kullanilanlar: set[str]) -> tuple[bool, str]:
    kelime = kelime.strip().upper()
    if len(kelime) < 2:
        return False, "En az 2 harfli bir kelime girmelisin."
    if kelime in kullanilanlar:
        return False, "Bu kelimeyi zaten kullandın!"
    if kelime not in SOZLUK:
        return False, "Bu kelime mevcut sözlükte bulunmuyor."

    gecici_havuz = havuz.copy()
    for harf in kelime:
        if harf in gecici_havuz:
            gecici_havuz.remove(harf)
        else:
            return False, f"Havuzda yeterli '{harf}' harfi yok."

    return True, "Geçerli kelime!"


def puan_hesapla(kelime: str) -> int:
    kelime = kelime.strip().upper()
    temel_puan = sum(HARF_PUANLARI.get(harf, 1) for harf in kelime)
    bonus = 15 if len(kelime) >= 4 else 0
    return temel_puan + bonus


def havuzu_yenile(havuz: list[str], kullanilan_kelime: str, hedef_boyut: int = 8) -> list[str]:
    yeni_havuz = havuz.copy()
    for harf in kullanilan_kelime.strip().upper():
        if harf in yeni_havuz:
            yeni_havuz.remove(harf)
    while len(yeni_havuz) < hedef_boyut:
        yeni_havuz.append(random.choice(HARF_HAVUZ_AGIRLIGI))
    return yeni_havuz


def olasi_kelime_bul(havuz: list[str], kullanilanlar: set[str]) -> str | None:
    adaylar = []
    for kelime in SOZLUK:
        if kelime in kullanilanlar:
            continue
        gecici = havuz.copy()
        uygun = True
        for harf in kelime:
            if harf in gecici:
                gecici.remove(harf)
            else:
                uygun = False
                break
        if uygun:
            adaylar.append(kelime)

    if not adaylar:
        return None
    adaylar.sort(key=puan_hesapla, reverse=True)
    return adaylar[0]


class KelimeAviUygulamasi:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Kelime Avı — Strateji Oyunu")
        self.root.geometry("700x560")
        self.root.resizable(False, False)
        self.root.configure(bg=BG_ANA)

        self.hedef_puan = 120
        self.baslangic_hamle = 8
        self.yeni_oyun_durumunu_kur()
        self._arayuzu_olustur()
        self._ekrani_guncelle("Harflere tıkla veya klavyeden yazarak kelime oluştur!", RENK_VURGU)

    def yeni_oyun_durumunu_kur(self):
        self.havuz = havuz_olustur(8)
        self.puan = 0
        self.kalan_hamle = self.baslangic_hamle
        self.yenileme_hakki = 2
        self.kullanilanlar = set()
        self.oyun_bitti = False

    def _arayuzu_olustur(self):
        # Üst Başlık
        baslik_frame = tk.Frame(self.root, bg=BG_ANA, pady=14)
        baslik_frame.pack(fill="x", padx=24)

        tk.Label(
            baslik_frame,
            text="KELİME AVI",
            font=("Helvetica", 20, "bold"),
            fg=RENK_BASLIK,
            bg=BG_ANA
        ).pack(side="left")

        tk.Label(
            baslik_frame,
            text="4+ harfli kelimeler +15 bonus verir",
            font=("Helvetica", 11),
            fg=RENK_ALT_METIN,
            bg=BG_ANA
        ).pack(side="right", pady=6)

        # Skor ve Durum Kartları
        durum_karti = tk.Frame(self.root, bg=BG_KART, padx=20, pady=14)
        durum_karti.pack(fill="x", padx=24)

        ust_satir = tk.Frame(durum_karti, bg=BG_KART)
        ust_satir.pack(fill="x")

        self.puan_label = tk.Label(
            ust_satir, text="", font=("Helvetica", 14, "bold"), fg=RENK_VURGU, bg=BG_KART
        )
        self.puan_label.pack(side="left")

        self.hamle_label = tk.Label(
            ust_satir, text="", font=("Helvetica", 14, "bold"), fg=RENK_BASARI, bg=BG_KART
        )
        self.hamle_label.pack(side="right")

        # İlerleme Çubuğu (Canvas ile)
        self.progress_canvas = tk.Canvas(
            durum_karti, width=610, height=12, bg="#334155", highlightthickness=0
        )
        self.progress_canvas.pack(pady=(10, 2))
        self.progress_bar = self.progress_canvas.create_rectangle(0, 0, 0, 12, fill=RENK_VURGU, width=0)

        # Harf Havuzu Paneli
        havuz_karti = tk.Frame(self.root, bg=BG_KART, padx=16, pady=16)
        havuz_karti.pack(fill="x", padx=24, pady=14)

        tk.Label(
            havuz_karti,
            text="HARF HAVUZU (Tıklayarak harf seçebilirsin)",
            font=("Helvetica", 10, "bold"),
            fg=RENK_ALT_METIN,
            bg=BG_KART
        ).pack(pady=(0, 10))

        self.tas_frame = tk.Frame(havuz_karti, bg=BG_KART)
        self.tas_frame.pack()

        self.harf_kutulari = []
        for _ in range(8):
            kutu = tk.Frame(
                self.tas_frame, width=62, height=68, bg=BG_TAS, cursor="hand2"
            )
            kutu.pack_propagate(False)
            kutu.pack(side="left", padx=5)

            harf_lbl = tk.Label(
                kutu, text="", font=("Helvetica", 20, "bold"), fg="#0F172A", bg=BG_TAS
            )
            harf_lbl.place(relx=0.5, rely=0.42, anchor="center")

            puan_lbl = tk.Label(
                kutu, text="", font=("Helvetica", 9, "bold"), fg="#475569", bg=BG_TAS
            )
            puan_lbl.place(relx=0.82, rely=0.80, anchor="center")

            self.harf_kutulari.append((kutu, harf_lbl, puan_lbl))

        # Kelime Giriş Alanı
        giris_frame = tk.Frame(self.root, bg=BG_ANA, pady=4)
        giris_frame.pack()

        self.giris_entry = tk.Entry(
            giris_frame,
            width=18,
            font=("Helvetica", 18, "bold"),
            justify="center",
            bg="#1E293B",
            fg="#F8FAFC",
            insertbackground="#F8FAFC",
            relief="flat",
            bd=8
        )
        self.giris_entry.pack(side="left", padx=8)
        self.giris_entry.bind("<Return>", lambda event: self.kelime_gonder())

        self.gonder_btn = self._stil_buton(
            giris_frame, "Kelimeyi Gönder", "#0284C7", "#F8FAFC", self.kelime_gonder
        )
        self.gonder_btn.pack(side="left", padx=4)

        self.temizle_btn = self._stil_buton(
            giris_frame, "Temizle", "#334155", "#E2E8F0", self.giris_temizle
        )
        self.temizle_btn.pack(side="left", padx=4)

        # Strateji ve Kontrol Butonları
        kontrol_frame = tk.Frame(self.root, bg=BG_ANA, pady=10)
        kontrol_frame.pack()

        self.ipucu_btn = self._stil_buton(
            kontrol_frame, "Akıllı İpucu", "#B45309", "#FEF3C7", self.ipucu_goster
        )
        self.ipucu_btn.pack(side="left", padx=6)

        self.yenile_btn = self._stil_buton(
            kontrol_frame, "Harfleri Değiştir (2)", "#4338CA", "#E0E7FF", self.havuzu_degistir
        )
        self.yenile_btn.pack(side="left", padx=6)

        self.yeni_oyun_btn = self._stil_buton(
            kontrol_frame, "Yeni Oyun", "#0F766E", "#CCFBF1", self.yeni_oyun_baslat
        )
        self.yeni_oyun_btn.pack(side="left", padx=6)

        # Mesaj Kutusu
        mesaj_karti = tk.Frame(self.root, bg=BG_KART, padx=16, pady=12)
        mesaj_karti.pack(fill="x", padx=24, pady=(4, 8))

        self.durum_label = tk.Label(
            mesaj_karti,
            text="",
            font=("Helvetica", 12, "bold"),
            fg=RENK_VURGU,
            bg=BG_KART,
            wraplength=610,
            justify="center"
        )
        self.durum_label.pack()

        # Kullanılan Kelimeler Alt Bilgisi
        self.kullanilan_label = tk.Label(
            self.root,
            text="",
            font=("Helvetica", 10),
            fg=RENK_ALT_METIN,
            bg=BG_ANA,
            wraplength=640,
            justify="center"
        )
        self.kullanilan_label.pack(pady=4)

    def _stil_buton(self, parent, metin: str, bg_renk: str, fg_renk: str, komut) -> tk.Label:
        btn = tk.Label(
            parent,
            text=metin,
            font=("Helvetica", 11, "bold"),
            bg=bg_renk,
            fg=fg_renk,
            padx=14,
            pady=8,
            cursor="hand2"
        )
        btn.bind("<Button-1>", lambda e: komut())
        return btn

    def _harf_ekle(self, harf: str):
        if not self.oyun_bitti:
            self.giris_entry.insert(tk.END, harf)
            self.giris_entry.focus_set()

    def giris_temizle(self):
        self.giris_entry.delete(0, tk.END)

    def _ekrani_guncelle(self, mesaj: str, mesaj_rengi: str = RENK_VURGU):
        self.puan_label.config(text=f"Skor: {self.puan} / {self.hedef_puan}")
        self.hamle_label.config(text=f"Kalan Hamle: {self.kalan_hamle}")
        self.yenile_btn.config(text=f"Harfleri Değiştir ({self.yenileme_hakki})")

        # İlerleme barını güncelle
        oran = min(1.0, self.puan / self.hedef_puan)
        self.progress_canvas.coords(self.progress_bar, 0, 0, int(610 * oran), 12)
        bar_rengi = RENK_BASARI if oran >= 1.0 else RENK_VURGU
        self.progress_canvas.itemconfig(self.progress_bar, fill=bar_rengi)

        # Harf taşlarını güncelle
        for i, harf in enumerate(self.havuz):
            puan_degeri = HARF_PUANLARI.get(harf, 1)
            kutu, harf_lbl, puan_lbl = self.harf_kutulari[i]
            kutu_rengi = BG_TAS if not self.oyun_bitti else "#64748B"

            kutu.config(bg=kutu_rengi)
            harf_lbl.config(text=harf, bg=kutu_rengi)
            puan_lbl.config(text=str(puan_degeri), bg=kutu_rengi)

            for widget in (kutu, harf_lbl, puan_lbl):
                widget.bind("<Button-1>", lambda e, h=harf: self._harf_ekle(h))
                if not self.oyun_bitti:
                    widget.bind(
                        "<Enter>",
                        lambda e, k=kutu, hl=harf_lbl, pl=puan_lbl: (
                            k.config(bg=BG_TAS_HOVER),
                            hl.config(bg=BG_TAS_HOVER),
                            pl.config(bg=BG_TAS_HOVER),
                        ),
                    )
                    widget.bind(
                        "<Leave>",
                        lambda e, k=kutu, hl=harf_lbl, pl=puan_lbl: (
                            k.config(bg=BG_TAS),
                            hl.config(bg=BG_TAS),
                            pl.config(bg=BG_TAS),
                        ),
                    )

        self.giris_entry.config(state="normal" if not self.oyun_bitti else "disabled")
        self.durum_label.config(text=mesaj, fg=mesaj_rengi)

        if self.kullanilanlar:
            liste_metni = " • ".join(sorted(self.kullanilanlar))
            self.kullanilan_label.config(text=f"Bulunan Kelimeler: {liste_metni}")
        else:
            self.kullanilan_label.config(text="Bulunan Kelimeler: Henüz yok")

    def kelime_gonder(self):
        if self.oyun_bitti:
            return

        kelime = self.giris_entry.get().strip().upper()
        gecerli, mesaj = kelime_gecerli_mi(kelime, self.havuz, self.kullanilanlar)

        if not gecerli:
            self._ekrani_guncelle(f"❌ {mesaj}", RENK_HATA)
            return

        kazanilan = puan_hesapla(kelime)
        self.puan += kazanilan
        self.kalan_hamle -= 1
        self.kullanilanlar.add(kelime)
        self.havuz = havuzu_yenile(self.havuz, kelime, hedef_boyut=8)
        self.giris_temizle()

        if self.puan >= self.hedef_puan:
            self.oyun_bitti = True
            self._ekrani_guncelle(
                f"🎉 Tebrikler! '{kelime}' (+{kazanilan} puan) ile hedef puana ulaştın!",
                RENK_BASARI
            )
        elif self.kalan_hamle <= 0:
            self.oyun_bitti = True
            self._ekrani_guncelle(
                f"⏳ Hamle hakkın bitti! Final skorun: {self.puan} / {self.hedef_puan}.",
                RENK_HATA
            )
        else:
            self._ekrani_guncelle(
                f"✅ '{kelime}' kabul edildi! +{kazanilan} puan kazandın.",
                RENK_BASARI
            )

    def havuzu_degistir(self):
        if self.oyun_bitti:
            return
        if self.yenileme_hakki <= 0:
            self._ekrani_guncelle("⚠️ Harf değiştirme hakkın kalmadı!", RENK_HATA)
            return

        self.yenileme_hakki -= 1
        self.havuz = havuz_olustur(8)
        self.giris_temizle()
        self._ekrani_guncelle(
            f"🔄 Harf havuzu yenilendi! Kalan değiştirme hakkın: {self.yenileme_hakki}",
            RENK_VURGU
        )

    def ipucu_goster(self):
        if self.oyun_bitti:
            return

        onerilen = olasi_kelime_bul(self.havuz, self.kullanilanlar)
        if onerilen:
            puan_degeri = puan_hesapla(onerilen)
            self._ekrani_guncelle(
                f"💡 İpucu: Mevcut harflerle '{onerilen}' kelimesini kurabilirsin ({puan_degeri} puan).",
                RENK_IPUCU
            )
        else:
            self._ekrani_guncelle(
                "💡 Bu havuzda hazır kelime bulunamadı; 'Harfleri Değiştir' butonunu kullanabilirsin.",
                RENK_IPUCU
            )

    def yeni_oyun_baslat(self):
        self.yeni_oyun_durumunu_kur()
        self.giris_temizle()
        self._ekrani_guncelle("Yeni oyun başladı! Bol şans.", RENK_VURGU)


if __name__ == "__main__":
    pencere = tk.Tk()
    uygulama = KelimeAviUygulamasi(pencere)
    pencere.mainloop()