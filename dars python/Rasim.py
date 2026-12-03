from PIL import Image


def rasmni_ikkilik_art_qil(rasm_yoli, kenglik=100, chiqish_fayli="natija.txt"):
    img = Image.open(rasm_yoli).convert("L")

    w, h = img.size
    nisbat = h / w
    balandlik = int(kenglik * nisbat * 0.5)

    img = img.resize((kenglik, balandlik))
    piksellar = list(img.getdata())

    chegara = 110
    qatorlar = []

    for y in range(balandlik):
        qator = ""
        for x in range(kenglik):
            yorqinlik = piksellar[y * kenglik + x]
            if yorqinlik > chegara:
                qator += "1"
            else:
                qator += "0"
        qatorlar.append(qator)

    natija_matn = "\n".join(qatorlar)
    print(natija_matn)

    with open(chiqish_fayli, "w", encoding="utf-8") as f:
        f.write(natija_matn)


rasmni_ikkilik_art_qil("photo_2026-12-03_17-54-46.jpg", kenglik=110)