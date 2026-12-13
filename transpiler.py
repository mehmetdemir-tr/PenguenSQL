import argparse
import os
import re

SOZLUK = {
    "dahilet": "#include",
    "tanimla": "#define",
    "egertanimli": "#ifdef",
    "kosulsonu": "#endif",

    "ana_fonksiyon": "main",

    "yazdir": "printf",
    "dyazdirf": "fprintf",
    "fyazdir": "fprintf",
    "snyazdir": "snprintf",
    "karakterkoy": "putchar",
    "kaldir": "remove",

    "eger": "if",
    "yoksa": "else",
    "degis": "switch",
    "kalip": "case",
    "varsayilan": "default",
    "icin": "for",
    "sirada": "while",
    "yap": "do",
    "kir": "break",
    "devamet": "continue",
    "don": "return",
    "git": "goto",
    "basla": "{",
    "bitir": "}",
    "dogru": "true",
    "yanlis": "false",

    "oto": "auto",
    "kaydet": "register",
    "statik": "static",
    "dis": "extern",

    "yapi": "struct",
    "birlik": "union",
    "turtanimi": "typedef",
    "secenek": "enum",

    "buyukluk": "sizeof",
    "iboyut": "ssize_t",
    "boyut": "size_t",
    "hizala": "_Alignas",
    "hizaboyutu": "_Alignof",
    "yerel_ip": "_Thread_local",
    "statik_iddia": "_Static_assert",
    "donusyapma": "_Noreturn",
    "jenerik": "_Generic",

    "satirici": "inline",
    "sabit": "const",
    "degisken": "volatile",
    "kisitla": "restrict",
    "_Atomik": "_Atomic",

    "mantiksal": "_Bool",
    "tamsayi": "int",
    "karakter": "char",
    "sayi": "float",
    "cifte": "double",
    "bosluk": "void",
    "kisa": "short",
    "uzun": "long",
    "imzali": "signed",
    "imzasiz": "unsigned",
    "karmasik": "_Complex",
    "sanal": "_Imaginary",

    "BOS": "NULL",
    "bosisaretcisi": "nullptr"
}

def cevir(turkce_kodu):
    anahtarlar = sorted(SOZLUK, key=len, reverse=True)
    desen = (
        r'''("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|//.*?$|/\*.*?\*/)'''
        r'''|\b(''' + "|".join(re.escape(anahtar) for anahtar in anahtarlar) + r''')\b'''
    )

    def degistir(eslesme):
        if eslesme.group(1):
            return eslesme.group(1)
        return SOZLUK[eslesme.group(2)]

    c_kodu = re.sub(desen, degistir, turkce_kodu, flags=re.MULTILINE | re.DOTALL)
    return "#include <stdio.h>\n#include <stdbool.h>\n\n" + c_kodu


def main():
    ayristirici = argparse.ArgumentParser(
        description="TurkishC (.turkc) dosyasını C (.c) dosyasına çevirir."
    )
    ayristirici.add_argument("girdi", help="Çevrilecek .turkc dosyası")
    ayristirici.add_argument(
        "-o", "--cikti", help="Üretilecek C dosyası (varsayılan: girdi adı .c)"
    )
    argumanlar = ayristirici.parse_args()

    cikti_yolu = argumanlar.cikti
    if cikti_yolu is None:
        cikti_yolu = os.path.splitext(argumanlar.girdi)[0] + ".c"

    with open(argumanlar.girdi, "r", encoding="utf-8") as girdi_dosyasi:
        turkce_kodu = girdi_dosyasi.read()

    c_kodu = cevir(turkce_kodu)

    with open(cikti_yolu, "w", encoding="utf-8") as cikti_dosyasi:
        cikti_dosyasi.write(c_kodu)

    print(f"{cikti_yolu} oluşturuldu.")


if __name__ == "__main__":
    main()