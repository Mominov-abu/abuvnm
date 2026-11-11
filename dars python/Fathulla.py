#/////////////////////////// 11. Matnda berilgan belgining barcha uchragan indekslarini chiqaring.
# matn = "salom dunyo, salom"
# belgi = "s"
# print(f"'{belgi}' belgisining indekslari")
# for i in range(len(matn)):
#     if matn[i] == belgi:
#         print(i)


#///////////////////////////  12. Matndagi katta va kichik harflar sonini topping.
# matn = "Salom Dunyo 2026!"
# katta_soni = 0
# kichik_soni = 0

# for harf in matn:
#     if harf.isupper():
#         katta_soni += 1
#     elif harf.islower():
#         kichik_soni += 1

# print(f"Katta harflar soni: {katta_soni}")
# print(f"Kichik harflar soni: {kichik_soni}")

#///////////////////////////  13. Matndagi barcha probellarni chiziq ( _) belgisiga bog'lanish.

# matn = "Python dasturlash tili juda qiziqarli"
# yangi_matn = matn.replace(" ", "_")
# print(yangi_matn)


#///////////////////////////  14. Matndagi barcha raqamlarni o'chirib, qolgan qiymatlardan yangi satr hosil qiling.
# matn = "Ozbekiston buyuk davlat 1-oktabr"
# yangi_matn = ""

# for belgi in matn:
#     if not belgi.isdigit():
#         yangi_matn += belgi

# print(yangi_matn)

#///////////////////////////  15. Matnning har bir so'zini bosh harf bilan yozing ( title()) va
# # natijani barcha harflari katta bo'lgan ko'rinish bilan birga chiqaring.

# matn = "python dasturlash tili"
# title_matn = matn.title()
# katta_matn = matn.upper()

# print(f"Title ko'rinishi: {title_matn}")
# print(f"Barcha harflari katta: {katta_matn}")

#/////////////////////////// 16 Matnning registrini teskarisiga o'zgartiring ( swapcase()ni ishlatmasdan, sikl yordam).

# matn = "Salom Dunyo 123!"
# natija = ""

# for harf in matn:
#     if harf.isupper():
#         natija += harf.lower()
#     elif harf.islower():
#         natija += harf.upper()
#     else:
#         natija += harf

# print(natija)

#///////////////////////////  17. Matndagi har bir unli harfni *belgisiga almashtiring.


# matn = "salom dunyo"
# unlilar = "aeiouao'o'i"  # o'zbek/ingliz unlilari
# natija = ""

# for harf in matn:
#     if harf.lower() in unlilar:
#         natija += "*"
#     else:
#         natija += harf

# print(natija)



#///////////////////////////  18. Kiritilgan parol kuchliligini: kamida 8 ta belgi, kamida bitta katta harf,
# bitta kichik harf va bitta raqam bo'lishi kerak.


# parol = input("Parolni kiriting: ")

# uzunlik = len(parol) >= 8
# katta_bor = any(h.isupper() for h in parol)
# kichik_bor = any(h.islower() for h in parol)
# raqam_bor = any(h.isdigit() for h in parol)

# if uzunlik and katta_bor and kichik_bor and raqam_bor:
#     print("Parol yetarlicha kuchli!")
# else:
#     print("Parol talabga javob bermaydi (kamida 8 ta belgi, katta-kichik harf va raqam bo'lishi shart).")


#///////////////////////////  19. Elektron pochta manzili kiritiladi. Unda @belgisi va undan keyin .belgisi hamda manzil prolsiz borligini.

# email = input("Email manzilini kiriting: ")

# if "@" in email and "." in email and " " not in email:
#     # Nuqta @ dan keyin kelishini tekshirish uchun:
#     if email.find("@") < email.rfind("."):
#         print("Email manzili to'g'ri formatda.")
#     else:
#         print("Xatolik: '.' belgisi '@' dan keyin kelishi kerak.")
# else:
#     print("Xatolik: '@', '.' belgilari qatnashishi va probel bo'lmasligi kerak.")


#///////////////////////////  20 Sezar shifri: kbilan matnni ta siljitish shifrlang va qayta deshifrlang (kichik lotin harflari uchun).


# matn = "salom"
# k = 3
# shifrlangan = ""
#
# for belgi in matn:
#     if 'a' <= belgi <= 'z':
#         # Alifbo bo'ylab k ta siljitish
#         yangi_kod = ord('a') + (ord(belgi) - ord('a') + k) % 26
#         shifrlangan += chr(yangi_kod)
#     else:
#         shifrlangan += belgi

# print(f"Shifrlangan: {shifrlangan}")



#///////////////////////////  21. Telefon telefon +998XXXXXXXXXko'rinishida kiritiladi.
#U +998bilan keyinni va qolgan 9 belgi raqam qayd etildi.

# telefon = "+998930794007"

# shart1 = telefon.startswith("+998")
# qolgan_qism = telefon[4:]
# shart2 = len(qolgan_qism) == 9 and qolgan_qism.isdigit()

# if shart1 and shart2:
#     print("Telefon raqami to'g'ri kiritildi.")
# else:
#     print("Telefon raqami formati xato!")

#///////////////////////////  22. Fayl nomi kiritiladi. Uning kengaytmasini aniqlang 
#(masalan, "hisobot.docx" → "docx") va ".py"bilan tugashini qayta ishlash.

# fayl_nomi = "script.py"
# if "." in fayl_nomi:
#     kengaytma = fayl_nomi.split(".")[-1]
#     print(f"Fayl kengaytmasi: {kengaytma}")
# else:
#     print("Kengaytma topilmadi.")

# if fayl_nomi.endswith(".py"):
#     print("Bu Python fayli (.py bilan tugaydi).")
# else:
#     print("Bu Python fayli emas.")

