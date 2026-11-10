#////////////////////////////////////// 1. Ism va familiyani birlashtirish va uzunligini chiqarish

# ism = input("Ismingizni kiriting: ")
# familiya = input("Familiyangizni kiriting: ")

# ism_familiya = ism + " " + familiya

# print("To'liq ism:", ism_familiya)
# print("Uzunligi:", len(ism_familiya))





# ////////////////////////////////////// 2. Birinchi, o‘rtadagi va oxirgi belgilarni chiqarish

# matn = input("Matn kiriting: ")

# print("Birinchi belgi:", matn[0])
# print("O'rtadagi belgi:", matn[len(matn)//2])
# print("Oxirgi belgi:", matn[-1])


# ////////////////////////////////////// 3. Kiritilgan satrni teskari tartibda chiqarish

# matn = input("Matn kiriting: ")

# print("Teskari matn:", matn[::-1])



# ////////////////////////////////////// 4. Faqat juft indeksli belgilarni chiqarish

# matn = input("Matn kiriting: ")

# print("Juft indeksli belgilar:", matn[::2])


# ////////////////////////////////////// 5. Kiritilgan so‘z palindrom ekanini aniqlash

# soz = input("So'z kiriting: ")

# if soz.lower() == soz[::-1].lower():
#     print("Palindrom")
# else:
#     print("Palindrom emas")



# ////////////////////////////////////// 6. Birinchi va oxirgi belgilarni almashtirish

# matn = input("Matn kiriting: ")

# yangi = matn[-1] + matn[1:-1] + matn[0]

# print("Yangi satr:", yangi)



# ////////////////////////////////////// 7. Matndagi unli harflar sonini topish

# matn = input("Matn kiriting: ")

# unlilar = "aeiou"
# sanoq = 0

# for harf in matn.lower():
#     if harf in unlilar:
#         sanoq += 1

# print("Unli harflar soni:", sanoq)



# ////////////////////////////////////// 8. Berilgan belgi necha marta uchrashini sikl yordamida sanash

# matn = input("Matn kiriting: ")
# belgi = input("Belgi kiriting: ")

# sanoq = 0

# for harf in matn:
#     if harf == belgi:
#         sanoq += 1

# print("Belgi qatnashgan soni:", sanoq)




# ////////////////////////////////////// 9. Harflar, raqamlar, probellar va boshqa belgilar sonini sanash

# matn = input("Matn kiriting: ")

# harf = 0
# raqam = 0
# probel = 0
# boshqa = 0

# for belgi in matn:
#     if belgi.isalpha():
#         harf += 1
#     elif belgi.isdigit():
#         raqam += 1
#     elif belgi.isspace():
#         probel += 1
#     else:
#         boshqa += 1

# print("Harflar:", harf)
# print("Raqamlar:", raqam)
# print("Probellar:", probel)
# print("Boshqa belgilar:", boshqa)




#////////////////////////////////////// 10. Belgining birinchi va oxirgi uchragan indekslarini topish

# matn = input("Matn kiriting: ")
# belgi = input("Belgi kiriting: ")

# birinchi = matn.find(belgi)
# oxirgi = matn.rfind(belgi)

# if birinchi != -1:
#     print("Birinchi indeks:", birinchi)
#     print("Oxirgi indeks:", oxirgi)
# else:
#     print("Belgi topilmadi")