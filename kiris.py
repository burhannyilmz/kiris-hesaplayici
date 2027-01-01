"""Basit mesnetli kiriş hesaplayıcı.

Tekil ve düzgün yayılı yükler için mesnet tepkilerini, kesme kuvveti (V)
ve eğilme momenti (M) diyagramlarını bulur.

Birimler: uzunluk m, tekil yük kN, yayılı yük kN/m, moment kNm.
İşaret kabulü: yükler aşağı yönde pozitif, kirişin altını çeken moment pozitif.
"""

import matplotlib.pyplot as plt
import numpy as np


class Kiris:
    def __init__(self, L):
        if L <= 0:
            raise ValueError("Açıklık sıfırdan büyük olmalı.")
        self.L = L
        self.tekil = []    # (P, a): P yükü, sol mesnetten a kadar uzakta
        self.yayili = []   # (w, a, b): w yükü, a ile b arasında

    def tekil_yuk_ekle(self, P, a):
        if not 0 <= a <= self.L:
            raise ValueError("Yük kirişin üzerinde olmalı.")
        self.tekil.append((P, a))

    def yayili_yuk_ekle(self, w, a, b):
        if not 0 <= a < b <= self.L:
            raise ValueError("Yayılı yük için 0 <= başlangıç < bitiş <= L olmalı.")
        self.yayili.append((w, a, b))

    def tepkiler(self):
        """Mesnet tepkileri (RA, RB)."""
        toplam = 0.0
        moment_A = 0.0
        for P, a in self.tekil:
            toplam += P
            moment_A += P * a
        for w, a, b in self.yayili:
            bileske = w * (b - a)            # yayılı yükün bileşkesi
            toplam += bileske
            moment_A += bileske * (a + b) / 2  # bileşke yükün ortasından geçer
        RB = moment_A / self.L               # A noktasına göre moment dengesi
        RA = toplam - RB                     # düşey denge
        return RA, RB

    def kesme(self, x):
        """x kesitinin hemen sağındaki kesme kuvveti."""
        V = self.tepkiler()[0]
        for P, a in self.tekil:
            if x >= a:
                V -= P
        for w, a, b in self.yayili:
            V -= w * (min(max(x, a), b) - a)
        return V

    def moment(self, x):
        """x kesitindeki eğilme momenti."""
        M = self.tepkiler()[0] * x
        for P, a in self.tekil:
            if x > a:
                M -= P * (x - a)
        for w, a, b in self.yayili:
            if x > a:
                uzunluk = min(x, b) - a      # yükün kesitin solunda kalan kısmı
                M -= w * uzunluk * (x - a - uzunluk / 2)
        return M

    def _sinirlar(self):
        """Yüklerin başladığı, bittiği veya etkidiği noktalar."""
        noktalar = {0.0, float(self.L)}
        noktalar.update(float(a) for _, a in self.tekil)
        for _, a, b in self.yayili:
            noktalar.update((float(a), float(b)))
        return sorted(noktalar)

    def max_moment(self):
        """Mutlak değerce en büyük moment ve yeri (M, x).

        Moment, yük noktalarında veya kesme kuvvetinin sıfır olduğu yerde
        en büyük değerini alır. Bu yüzden sadece o noktalara bakılır.
        """
        sinirlar = self._sinirlar()
        adaylar = list(sinirlar)
        for x1, x2 in zip(sinirlar, sinirlar[1:]):
            w = sum(q for q, a, b in self.yayili if a <= x1 and x2 <= b)
            if w != 0:
                x0 = x1 + self.kesme(x1) / w  # V(x) = V1 - w(x - x1) = 0
                if x1 < x0 < x2:
                    adaylar.append(x0)
        x = max(adaylar, key=lambda nokta: abs(self.moment(nokta)))
        return self.moment(x), x

    def ciz(self, dosya=None):
        """Kesme ve moment diyagramlarını çizer, dosya verilirse kaydeder."""
        M_max, x_max = self.max_moment()
        x = np.linspace(0, self.L, 1000)
        # Tekil yüklerdeki sıçramanın dik görünmesi için ek noktalar
        ek = [n for _, a in self.tekil for n in (a - 1e-9, a) if 0 <= n <= self.L]
        x = np.sort(np.concatenate([x, ek, [x_max]]))
        V = [self.kesme(i) for i in x]
        M = [self.moment(i) for i in x]

        fig, (ust, alt) = plt.subplots(2, 1, figsize=(9, 6), sharex=True)
        ust.plot(x, V, color="tab:blue")
        ust.fill_between(x, V, alpha=0.2, color="tab:blue")
        ust.set_ylabel("V (kN)")
        ust.set_title("Kesme kuvveti diyagramı")

        alt.plot(x, M, color="tab:red")
        alt.fill_between(x, M, alpha=0.2, color="tab:red")
        alt.plot(x_max, M_max, "ko")
        alt.set_ylabel("M (kNm)")
        alt.set_xlabel("x (m)")
        alt.set_title(f"Moment diyagramı (Mmax = {M_max:.2f} kNm, x = {x_max:.2f} m)")
        alt.invert_yaxis()  # moment, çekme tarafına (alta) çizilir

        for eksen in (ust, alt):
            eksen.axhline(0, color="black", linewidth=1)
            eksen.grid(alpha=0.3)
        fig.tight_layout()
        if dosya:
            fig.savefig(dosya, dpi=150)
        return fig


def sayi_al(soru):
    """Kullanıcıdan sayı alır, 2,5 ve 2.5 yazımlarını kabul eder."""
    while True:
        try:
            return float(input(soru).replace(",", "."))
        except ValueError:
            print("Lütfen bir sayı gir.")


def main():
    print("Basit mesnetli kiriş hesaplayıcı (kN, m)\n")
    while True:
        try:
            kiris = Kiris(sayi_al("Açıklık L (m): "))
            break
        except ValueError as hata:
            print(hata)

    while True:
        secim = input("\n[1] Tekil yük  [2] Yayılı yük  [3] Hesapla: ").strip()
        try:
            if secim == "1":
                P = sayi_al("P (kN): ")
                kiris.tekil_yuk_ekle(P, sayi_al("Sol mesnete uzaklık (m): "))
            elif secim == "2":
                w = sayi_al("w (kN/m): ")
                a = sayi_al("Başlangıç (m): ")
                kiris.yayili_yuk_ekle(w, a, sayi_al("Bitiş (m): "))
            elif secim == "3":
                if kiris.tekil or kiris.yayili:
                    break
                print("Önce en az bir yük ekle.")
            else:
                print("1, 2 veya 3 yaz.")
        except ValueError as hata:
            print(hata)

    RA, RB = kiris.tepkiler()
    M, x = kiris.max_moment()
    print(f"\nRA = {RA:.2f} kN\nRB = {RB:.2f} kN")
    print(f"Mmax = {M:.2f} kNm (x = {x:.2f} m)")
    kiris.ciz("diyagram.png")
    print("Diyagram diyagram.png olarak kaydedildi.")
    plt.show()


if __name__ == "__main__":
    main()
