import os

dosya_adi = "notlar.txt"


def notlari_yukle():
    notlar = []
    if not os.path.exists(dosya_adi):
        return notlar

    with open(dosya_adi, "r", encoding="utf-8") as dosya:
        for satir in dosya:
            satir = satir.strip()
            if not satir or "|" not in satir:
                continue
            durum, metin = satir.split("|", 1)
            notlar.append({"bitti": durum == "1", "metin": metin})
    return notlar


def notlari_kaydet(notlar):
    with open(dosya_adi, "w", encoding="utf-8") as dosya:
        for not_item in notlar:
            durum = "1" if not_item["bitti"] else "0"
            dosya.write(f"{durum}|{not_item['metin']}\n")


def not_ekle(notlar):
    metin = input("Not yaz: ").strip()
    if not metin:
        print("Boş olmaz, bir şey yaz.")
        return
    metin = metin.replace("\n", " ").replace("|", "/")
    notlar.append({"bitti": False, "metin": metin})
    notlari_kaydet(notlar)
    print("Eklendi.")


def notlari_goster(notlar):
    if not notlar:
        print("\nHiç not yok.")
        return

    print("\n--- Notlarım ---")
    for i, not_item in enumerate(notlar, start=1):
        isaret = "x" if not_item["bitti"] else " "
        print(f"{i}. [{isaret}] {not_item['metin']}")


def durum_degistir(notlar):
    notlari_goster(notlar)
    if not notlar:
        return

    try:
        secim = int(input("Hangisinin durumunu değiştirelim (no): ").strip())
    except ValueError:
        print("Sayı yazmalısın.")
        return

    if secim < 1 or secim > len(notlar):
        print("Öyle bir numara yok.")
        return

    notlar[secim - 1]["bitti"] = not notlar[secim - 1]["bitti"]
    notlari_kaydet(notlar)
    print("Güncellendi.")


def not_sil(notlar):
    notlari_goster(notlar)
    if not notlar:
        return

    try:
        secim = int(input("Hangisini silelim (no): ").strip())
    except ValueError:
        print("Sayı yazmalısın.")
        return

    if secim < 1 or secim > len(notlar):
        print("Öyle bir numara yok.")
        return

    silinen = notlar.pop(secim - 1)
    notlari_kaydet(notlar)
    print(f"'{silinen['metin']}' silindi.")


def baslat():
    notlar = notlari_yukle()

    while True:
        print("\n1 - Not ekle")
        print("2 - Notları gör")
        print("3 - Bitti / bitmedi yap")
        print("4 - Not sil")
        print("5 - Çık")

        secim = input("Seçim: ").strip()

        if secim == "1":
            not_ekle(notlar)
        elif secim == "2":
            notlari_goster(notlar)
        elif secim == "3":
            durum_degistir(notlar)
        elif secim == "4":
            not_sil(notlar)
        elif secim == "5":
            print("Görüşürüz.")
            break
        else:
            print("1-5 arası bir şey gir.")


if __name__ == "__main__":
    baslat()