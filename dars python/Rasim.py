from pathlib import Path
from PIL import Image, ImageOps


def rasmni_mayin_art_qil(
    rasm_yoli,
    kenglik=180,
    chiqish_fayli="natija.txt",
):
    # Qorong'udan yorug'gacha 10 bosqichli soyalar
    belgilar = " .:-=+*#%@"

    img = Image.open(rasm_yoli).convert("L")
    # Kontrastni avtomatik yaxshilash (soya va yorug'likni aniqroq ajratadi)
    img = ImageOps.autocontrast(img, cutoff=2)

    w, h = img.size
    nisbat = h / w
    balandlik = int(kenglik * nisbat * 0.5)

    # Silliq kichraytirish uchun LANCZOS filtridan foydalanamiz
    img = img.resize((kenglik, balandlik), Image.Resampling.LANCZOS)
    piksellar = list(img.getdata())

    qatorlar = []
    bosqich = len(belgilar) - 1

    for y in range(balandlik):
        qator = ""
        for x in range(kenglik):
            yorqinlik = piksellar[y * kenglik + x]
            indeks = int((yorqinlik / 255) * bosqich)
            qator += belgilar[indeks]
        qatorlar.append(qator)

    natija_matn = "\n".join(qatorlar)
    print(natija_matn)

    saqlash_yoli = Path(__file__).parent / chiqish_fayli
    with open(saqlash_yoli, "w", encoding="utf-8") as f:
        f.write(natija_matn)


if __name__ == "__main__":
    rasm_yoli = Path(__file__).parent / "Rasim.jpg"
    rasmni_mayin_art_qil(
        rasm_yoli=rasm_yoli,
        kenglik=180,
        chiqish_fayli="natija.txt",
    )