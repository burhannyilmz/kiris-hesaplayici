# Kiriş Hesaplayıcı

Basit mesnetli kirişlerde mesnet tepkilerini, kesme kuvveti ve eğilme momenti diyagramlarını hesaplayan web sayfası ve Python programı.

**Canlı sayfa:** https://burhannyilmz.github.io/kiris-hesaplayici/

![Örnek diyagram](ornek.svg)

Örnekteki kiriş: L = 6 m, sol mesnetten 2 m uzakta P = 10 kN, tüm açıklıkta w = 4 kN/m.

## Özellikler

- İstenen sayıda tekil ve düzgün yayılı yük (kısmi yayılı yük dahil)
- Mesnet tepkileri, maksimum moment ve yeri
- Kesme ve moment diyagramlarını PNG olarak kaydetme (Python sürümü)

## Web sürümü

`index.html` aynı hesabı tarayıcıda yapar, kurulum gerektirmez. Türkçe ve İngilizce kullanılabilir, diyagramlar değerler değiştikçe güncellenir.

## Python sürümünü çalıştırma

```
pip install numpy matplotlib
python kiris.py
```

Program açıklığı ve yükleri sorar, sonuçları ekrana yazar.

## Hesap yöntemi

1. Sağ mesnet tepkisi A noktasına göre moment dengesinden, sol mesnet tepkisi düşey dengeden bulunur.
2. Kesme kuvveti ve moment, kesitin solundaki kuvvetlerden kesim yöntemiyle hesaplanır.
3. Maksimum moment için yük noktalarına ve kesme kuvvetinin sıfır olduğu yerlere bakılır.

## Doğrulama

`python test_kiris.py` sonuçları PL/4, wL²/8, Pab/L ve 9wL²/128 formülleriyle karşılaştırır.

## Sınırlar

Sadece iki ucundan basit mesnetli kirişler içindir. Konsol ve sürekli kiriş, sehim ve kesit tahkiki yoktur. Eğitim amaçlıdır, gerçek projede kullanılmamalıdır.

## Geliştirme

Burhan Yılmaz tarafından yapay zeka desteğiyle (Claude) geliştirildi.
