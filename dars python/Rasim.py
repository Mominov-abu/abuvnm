from pathlib import Path
from PIL import Image


def rasmni_ikkilik_art_qil(
    rasm_yoli,
    kenglik=140,
    chegara=95,
    qorongu_belgi=" ",
    yorqin_belgi="1",
    chiqish_fayli="natija.txt",
):
    img = Image.open(rasm_yoli).convert("L")

    w, h = img.size
    nisbat = h / w
    balandlik = int(kenglik * nisbat * 0.5)

    img = img.resize((kenglik, balandlik))
    piksellar = list(img.getdata())

    qatorlar = []
    for y in range(balandlik):
        qator = ""
        for x in range(kenglik):
            yorqinlik = piksellar[y * kenglik + x]
            if yorqinlik > chegara:
                qator += yorqin_belgi
            else:
                qator += qorongu_belgi
        qatorlar.append(qator)

    natija_matn = "\n".join(qatorlar)
    print(natija_matn)

    saqlash_yoli = Path(__file__).parent / chiqish_fayli
    with open(saqlash_yoli, "w", encoding="utf-8") as f:
        f.write(natija_matn)


if __name__ == "__main__":
    rasm_yoli = Path(__file__).parent / "Rasim.jpg"
    rasmni_ikkilik_art_qil(
        rasm_yoli=rasm_yoli,
        kenglik=140,
        chegara=95,
        qorongu_belgi=" ",
        yorqin_belgi="1",
        chiqish_fayli="natija.txt",
    )