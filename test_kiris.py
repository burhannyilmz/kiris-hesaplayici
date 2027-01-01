"""Sonuçları bilinen formüllerle karşılaştırır. Çalıştırmak için: python test_kiris.py"""

from math import isclose

from kiris import Kiris


def test_ortada_tekil_yuk():
    # Mmax = PL/4
    k = Kiris(6)
    k.tekil_yuk_ekle(10, 3)
    assert k.tepkiler() == (5, 5)
    M, x = k.max_moment()
    assert isclose(M, 10 * 6 / 4) and isclose(x, 3)


def test_tam_yayili_yuk():
    # Mmax = wL^2/8
    k = Kiris(8)
    k.yayili_yuk_ekle(5, 0, 8)
    assert k.tepkiler() == (20, 20)
    M, x = k.max_moment()
    assert isclose(M, 5 * 8**2 / 8) and isclose(x, 4)


def test_eksantrik_tekil_yuk():
    # Mmax = Pab/L
    k = Kiris(5)
    k.tekil_yuk_ekle(20, 2)
    M, x = k.max_moment()
    assert isclose(M, 20 * 2 * 3 / 5) and isclose(x, 2)


def test_kismi_yayili_yuk():
    # Sol yarıda yayılı yük: RA = 3wL/8, Mmax = 9wL^2/128, x = 3L/8
    k = Kiris(8)
    k.yayili_yuk_ekle(4, 0, 4)
    RA, RB = k.tepkiler()
    assert isclose(RA, 12) and isclose(RB, 4)
    M, x = k.max_moment()
    assert isclose(M, 9 * 4 * 8**2 / 128) and isclose(x, 3)


def test_mesnetlerde_moment_sifir():
    k = Kiris(6)
    k.tekil_yuk_ekle(10, 2)
    k.yayili_yuk_ekle(4, 1, 5)
    assert isclose(k.moment(0), 0, abs_tol=1e-9)
    assert isclose(k.moment(6), 0, abs_tol=1e-9)


if __name__ == "__main__":
    for ad, test in list(globals().items()):
        if ad.startswith("test_"):
            test()
            print("Geçti:", ad)
