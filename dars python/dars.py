# Mssivlar bir olchovli












# import math

# list1 = list(range(1,12,3))
# print(list1)

# list2 = ["Abu"]*10
# print(list2)

# list3 = []
# print(list3)

# print(len(list1),len(list2),len(list3))


# sonlar = list(range(1,21))
# for i in sonlar: 
#     print(f"{i} ning ildizi {math.sqrt(i)} ga teng")

# print(sonlar[3:10])

# sonlar.append(25)
# sonlar.append("Mominov")
# print(sonlar)

# sonlar.pop()
# print(sonlar)

# sonlar.pop(0)
# print(sonlar)

# sonlar.insert(1,"Salom jonm")
# print(sonlar)

# sonlar.remove(8)
# print(sonlar)


# sonlar1 = sonlar.copy()
# sonlar.clear()
# print(sonlar)
# print(sonlar1)


# guruh1 = ["Abu","Ali","Ibn","Sino"]
# guruh2 = ["Alisher","Navoiy","Amir","Temur"]

# guruh1.extend(guruh2)
# print(guruh1[4])

# 5 ta shahar nomidan iborat bolgan royhat 
# va birinchi, uchinchi va oxirgi shaharni chiqaring

# guruh3 = ["Toshkent","Samarqand","Fargona","Andijon","Xorazim"]

# print(guruh3[0],guruh3[2],guruh3[4])

# list5 = list(range(1,51,2))
# print(list5)

# n = int(input("N:"))
# list6 = [0]*n
# print(list6)

# n = int(input("n="))
# royxat = [0]*n
# for i in range*(n):
#     royxat[i] = int(input(f"{i} - index kiriting:"))
# Faraz qilaylik, ro'yxat "sonlar" nomi bilan berilgan
# n = len(sonlar) mid = n // 2
# if n % 2 == 1: 
#     print(royxat)



# while True:
#     n = int(input("n:"))
#     if n == 0:
#         print("Dastur tugadi")
#         break



# parol = 1234
# i = 1
# while i <=5:
#     foy = int(int(input("Parolni kiriting:")))
#     if foy == parol:
#         print("Marhamat")
#         break
#     elif i == 5:
#         print("Bloklandi")
#     else:
#         print(f"Sizda{5-i} ta urinish qoldi. \nIltimos parolni qaytadan kiriting")
#         i +=1

# n = int(input("n sonini kiriting:"))
# son = 0
# for i  in range(1, n +1):
#     if n % i == 0:
#         son +=1
# if son ==2:
#     print("Tub son")
# else:
#     print("Tub son emas")

#Uyga vazifa








#1.	n ta son kiritib, ularning yig'indisi va o'rtacha qiymatini sum() ishlatmasdan toping.
# n = int(input("n ni kiriting: ")) 
# yigindi = 0 
# for i in range(n):
#     yigindi += float(input(f"{i+1}-sonni kiriting: ")) 
# ortacha = yigindi / n if n > 0 else 0 
# print("Yigindi:", yigindi) 
# print("Ortacha qiymat:", ortacha)




#2.	Ro'yxatdagi toq indeksli elementlar yig'indisini va juft indeksli elementlar yig'indisini solishtiring
# lst = [10, 20, 30, 40, 50, 60] 
# juft_sum = 0 
# toq_sum = 0
# for i in range(len(lst)): 
#     if i % 2 == 0: 
#         juft_sum += lst[i] 
#     else: toq_sum += lst[i]
# print("Juft indekslar yig'indisi:", 
#     juft_sum) 
# print("Toq indekslar yig'indisi:", toq_sum) 
# if juft_sum > toq_sum: 
#     print("Juft indeksdagilar yigindisi katta") 
# elif toq_sum > juft_sum: 
#     print("Toq indeksdagilar yigindisi katta") 
# else: 
#     print("Teng")



#3.	Ro'yxatdagi musbat elementlar ko'paytmasini toping (musbat element bo'lmasa, mos xabar chiqaring).

# lst = [-2, 5, -3, 4, 0, 3] 
# kopaytma = 1 
# bor = False
# for x in lst: 
#     if x > 0: 
#         kopaytma *= x 
#         bor = True
#     if bor: 
#         print("Musbat elementlar ko'paytmasi:", kopaytma) 
#     else: 
#         print("Musbat element bolmasa")




#4.	Haftalik xarajatlar (7 ta qiymat) kiritilsin: umumiy xarajat va kunlik o'rtacha xarajatni toping
# xarajatlar = [] 
# for i in range(1, 8):
#     xarajatlar.append(float(input(f"{i}-kunlik xarajatni kiriting:")))
# umumiy = sum(xarajatlar)
# ortacha = umumiy / 7 
# print("Umumiy xarajat:", umumiy)
# print("Kunlik ortacha xarajat:", ortacha)





#5.	Ro'yxat elementlarining o'rtacha qiymatiga eng yaqin elementni toping.
# lst = [10, 15, 20, 30, 40] 
# ortacha = sum(lst) / len(lst)
# eng_yaqin = lst[0] 
# eng_kichik_farq = abs(lst[0] - ortacha)
# for x in lst: 
#     farq = abs(x - ortacha) 
#     if farq < eng_kichik_farq: 
#         eng_kichik_farq = farq 
#         eng_yaqin = x
# print("Ortacha qiymat:", ortacha) 
# print("Eng yaqin element:", eng_yaqin)






#6.	Ro'yxatdagi eng katta va eng kichik element orasidagi farqni (diapazonni) max()/min() ishlatmasdan toping.
# lst = [15, 3, 9, 27, 4, 1] 
# katta = lst[0] 
# kichik = lst[0]
# for x in lst: 
#     if x > katta: 
#         katta = x 
#     if x < kichik: 
#         kichik = x
# farq = katta - kichik 
# print("Eng katta va eng kichik element farqi (diapazon):", farq)




#7.	Eng kichik elementning birinchi va oxirgi uchragan indeksini toping.
# lst = [5, 2, 8, 2, 9, 2, 7] 
# min_val = min(lst)
# birinchi_idx = None 
# oxirgi_idx = None
# for i in range(len(lst)): 
#     if lst[i] == min_val: 
#         if birinchi_idx is None: 
#             birinchi_idx = i 
#             xirgi_idx = i
# print("Eng kichik element:", min_val) 
# print("Birinchi uchrash indeksi:", birinchi_idx) 
# print("Oxirgi uchrash indeksi:", oxirgi_idx)





#8.Ro'yxatdagi ikkinchi eng katta elementni toping (eng katta element bir necha marta uchrashi mumkin).
# lst = [12, 45, 2, 45, 30, 25] 
# katta1 = None 
# katta2 = None
# for x in lst: 
#     if katta1 is None or x > katta1: 
#         katta2 = katta1 
#         katta1 = x 
#     elif x != katta1 and (katta2 is None or x > katta2): 
#         katta2 = x
# if katta2 is not None: 
#     print("Ikkinchi eng katta element:", katta2) 
# else: 
#     print("Ikkinchi eng katta element yo'q")




#9.Maksimal element nechta marta uchrashini bitta sikl yordamida aniqlang
# lst = [5, 9, 2, 9, 3, 9, 1] 
# maks = lst[0] 
# soni = 0
# for x in lst: 
#     if x > maks: 
#         maks = x 
#         soni = 1 
#     elif x == maks: 
#         soni += 1
# print("Maksimal element:", maks) 
# print("Uchrashlar soni:", soni)





#10.Ro'yxatdagi eng katta elementdan oldin joylashgan elementlar yig'indisini toping.
# lst = [2, 5, 3, 10, 7, 4] 
# max_idx = 0 
# for i in range(1, len(lst)): 
#     if lst[i] > lst[max_idx]: 
#         max_idx = i
# yigindi = 0 
# for i in range(max_idx): 
#     yigindi += lst[i]
# print("Eng katta elementgacha bolgan yigindi:", yigindi)




#11.Ro'yxatdagi musbat, manfiy va nol elementlar sonini bitta siklda sanang.
# lst = [-3, 0, 5, 2, -1, 0, 8] 
# musbat = 0 
# manfiy = 0 
# nol = 0
# for x in lst: 
#     if x > 0: 
#         musbat += 1 
#     elif x < 0: 
#         manfiy += 1 
#     else: 
#         nol += 1
# print("Musbatlar soni:", musbat) 
# print("Manfiylar soni:", manfiy) 
# print("Nollar soni:", nol)












# 15-Oktabr Mavzu: Bir olchovli massivlar










#13.	Ro'yxat elementlarini juft va toq sonlar ro'yxatlariga ajrating.
# sonlar = list(range(2,150,3))
# new_list = []
# for i in range(len(sonlar)):
#     if sonlar[i]>=10 and sonlar[i]<=99:
#         new_list.append(sonlar[i])

# juft_sonlar = []
# toq_sonlar = []

# for son in new_list:
#     if son % 2 == 0:
#         juft_sonlar.append(son)
#     else:
#         toq_sonlar.append(son)
# print(f"Toq sonlar:",toq_sonlar)
# print(f"Juft sonlar:",juft_sonlar)

#Ballar ro'yxatini baholarga aylantiring: 86,100, 5, 71,85, 4, 56,70,3, qolgani 2.
# royxat = [10,11,12,13,14,15]
# yangi_royxat = []
# for son in royxat:
#     yangi_royxat.append(son*2)
# print(f"Royxat",royxat)
# print(f"Yanfi royxat",yangi_royxat)


#Har bir elementni 2 ga ko'paytirib, natijalardan yangi ro'yxat hosil qiling; asl ro'yxat o'zgarmaganini ko'rsating.
# ballar = [92, 78, 65, 45, 88, 71, 56, 100, 40] 
# baholar = []
# for ball in ballar: 
#     if 86 <= ball <= 100: 
#         baholar.append(5) 
#     elif 71 <= ball <= 85: 
#         baholar.append(4) 
#     elif 56 <= ball <= 70: 
#         baholar.append(3) 
#     else: baholar.append(2)
# print("Asl ballar:", ballar) 
# print("Chiqarilgan baholar:", baholar)


# list1 = [1,2,3,4,5]
# list2 = list1*2
# print(list2)

#Chiziqli qidirish
# elementlar = ["Olma","Nok","Uzum","Bexi","Shaftoli","Uzum"]
# print(elementlar)
# qidir = "Uzum"
# for i in range(len(elementlar)):
#     if qidir == elementlar[i]:
#         print(f"{qidir} soni {i+1}-indeksda turibdi")


#Qidirish va saqlash algoritmlari
# x in a -->> True False

# a = [14, 7, 23, 7]
# qidiruv = 4
# for x in a:
#     if x == qidiruv:
#         print(f"{x} element mavjud {a} ning ichida")
#         break
#     else:
#         print(f"{x} mavjud emas")

# #enumerate(i,x) -->> i - index, x - element

# for i,x in enumerate(a):
#     print(f"{i} - indexda {x} turibdi")


# a = [14, 7, 23, 7]
# qidiruv = 7
# for i,x in enumerate(a):
#     if x == qidiruv:
#         print(f"{i}-indexda {x} element  {a} ning ichida")
# else:
#         print(f"{x} mavjud emas")



# sonlar = [1,2,3,4,5,6,7,8,9,10]
# qidir = 10
# if qidir in sonlar:
#     print(f"{qidir} mavjud")
# else:
#     print(f"{qidir} mavjud emas")


# print(f"{sonlar.index(qidir)} - indexda {qidir} turibdi")
# print(f"{sonlar.count(qidir)} - ta {qidir} bor")



# a = [-15,-14,-13,-12,-11,-10,9,8,7,6,5,4,3,2,1]
# n = len(a)
# # for i in range(n - 1):
# #     for j in range(n - 1 - i):
# #         if a[j] > a[j + 1]:
# #             a[j],a[j + 1] = a[j + 1], a[j]
# #     print(f"{i + 1} - otish: {a}")
# print(f"Sorted yordamida {sorted(a)}")   















# Ikki  olchovli massivlar


# a = "salom,alik,xayr"
# b = a.split(",")
# print(b)

# a = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9],
#     [10,11,12],
#     [13,14,15]
# ]
# print(a)
# print(a[0][0])
# print(a[0][-1])
# print(a[-1][-1])
# print(a[1])



# #Ustun ajratish
# ustun = []
# for qator in  a:
#     # ustun.append(qator[0])
#     ustun.append(qator[-1])    
# print(ustun)



# a = []
# for i in range(3):
#     qator = []
#     for j in range(3):
#         n = int(input(f"a [{i+1}] [{j+1}] = "))
#         qator.append(n)
#     a.append(qator)
# print(a)


# b = [[0]*4 for i in range(3)]
# print(b)



# a = []
# son = 1
# for i in range(3):
#     qator = []
#     for j in range(4):
#         qator.append(son)
#         son += 1
#     a.append(qator)
#     print(a [i])








# -------------------------------------------4 - Noyabr Mavzu: Stringlar--------------------------------------------------------


# ' - single quote
# " - double toute
# Bitta satr uchun ma'lumot oladi obyekt yaratadi

# text  = "salom bugun \"5\" baxo oldim"
# print(text)



# -------------------------------------------String bilan ishlash metodlari-------------------------------------------

# Python'da stringlar bilan ishlash uchun ko‘plab metodlar mavjud.



# upper() - Harflarni katta qiladi

# lower() - Harflarni kichik qiladi

# title() - Har bir so‘z boshini katta qiladi

# capitalize() - Birinchi harfni katta qiladi

# replace() - Matnni almashtiradi

# strip() - Ortiqcha bo‘sh joylarni olib tashlaydi

# find() - Belgining o‘rnini topadi



#-------------------------------------------Operatori yordamida formatlash-------------------------------------------
#Bu usulda maxsus belgilar orqali o‘zgaruvchilar matnga joylashtiriladi.



# %s - String (matn)

# %d - Butun son

# %f - Haqiqiy son

# %.2f - Verguldan keyin 2 ta raqam





#-------------------------------------------Index - Slicing-------------------------------------------

# text = "Ali kelyapti"
# print(text)
# text = text.replace("Ali","Vali")
# print(text)
# text = text.upper()
# print(text)
# text = text.lower()
# print(text)
# text = text.capitalize()
# print(text)
# text = text.title()
# print(text)





#-------------------------------------------1. Ism va familiyani birlashtirish va uzunligini chiqarish

# ism = input("Ismingizni kiriting: ")
# familiya = input("Familiyangizni kiriting: ")

# ism_familiya = ism + " " + familiya

# print("To'liq ism:", ism_familiya)
# print("Uzunligi:", len(ism_familiya))





# #-------------------------------------------2. Birinchi, o‘rtadagi va oxirgi belgilarni chiqarish

# matn = input("Matn kiriting: ")

# print("Birinchi belgi:", matn[0])
# print("O'rtadagi belgi:", matn[len(matn)//2])
# print("Oxirgi belgi:", matn[-1])


# #-------------------------------------------3. Kiritilgan satrni teskari tartibda chiqarish

# matn = input("Matn kiriting: ")

# print("Teskari matn:", matn[::-1])



# #-------------------------------------------4. Faqat juft indeksli belgilarni chiqarish

# matn = input("Matn kiriting: ")

# print("Juft indeksli belgilar:", matn[::2])


# #-------------------------------------------5. Kiritilgan so‘z palindrom ekanini aniqlash

# soz = input("So'z kiriting: ")

# if soz.lower() == soz[::-1].lower():
#     print("Palindrom")
# else:
#     print("Palindrom emas")



# #-------------------------------------------6. Birinchi va oxirgi belgilarni almashtirish

# matn = input("Matn kiriting: ")

# yangi = matn[-1] + matn[1:-1] + matn[0]

# print("Yangi satr:", yangi)



# #-------------------------------------------7. Matndagi unli harflar sonini topish

# matn = input("Matn kiriting: ")

# unlilar = "aeiou"
# sanoq = 0

# for harf in matn.lower():
#     if harf in unlilar:
#         sanoq += 1

# print("Unli harflar soni:", sanoq)



# #-------------------------------------------8. Berilgan belgi necha marta uchrashini sikl yordamida sanash

# matn = input("Matn kiriting: ")
# belgi = input("Belgi kiriting: ")

# sanoq = 0

# for harf in matn:
#     if harf == belgi:
#         sanoq += 1

# print("Belgi qatnashgan soni:", sanoq)




# #-------------------------------------------9. Harflar, raqamlar, probellar va boshqa belgilar sonini sanash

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




# #-------------------------------------------10. Belgining birinchi va oxirgi uchragan indekslarini topish

# matn = input("Matn kiriting: ")
# belgi = input("Belgi kiriting: ")

# birinchi = matn.find(belgi)
# oxirgi = matn.rfind(belgi)

# if birinchi != -1:
#     print("Birinchi indeks:", birinchi)
#     print("Oxirgi indeks:", oxirgi)
# else:
#     print("Belgi topilmadi")


# #-------------------------------------------11. Belgining barcha uchragan indekslarini chiqarish

# matn = input("Matn kiriting: ")
# belgi = input("Belgi kiriting: ")

# for i in range(len(matn)):
#     if matn[i] == belgi:
#         print("Indeks:", i)



# #-------------------------------------------12. Matndagi katta va kichik harflar sonini topish

# matn = input("Matn kiriting: ")

# katta = 0
# kichik = 0

# for belgi in matn:
#     if belgi.isupper():
#         katta += 1
#     elif belgi.islower():
#         kichik += 1

# print("Katta harflar:", katta)
# print("Kichik harflar:", kichik)


#------------------------------------- 10 Noyabr Mavzu: Stringlar oxirgi mavzu

# print("Salom","Dunyo", sep="-")
# print("a2 malumot", end="->")
# print("a2 malumot")
# a = "dastur"
# print(a.find("dasrurr"))
# print(a.find("a"))
# print(a.find("a"))
# print(a.find("a"))

# #Python - Stringlar: Dastur ichidan unli xarf nechtaligini qanday topadi



# matn = "Assalomu alaykum, Aka yaxshimisiz"
# unlilar = "aeuio'a" 
# sanoq = 0
# for harf in matn:
#     if harf in unlilar:
#         sanoq += 1
# print("Unli harflar soni:", sanoq)




# -------------------------------------------String bilan ishlash metodlari-------------------------------------------

# Python'da stringlar bilan ishlash uchun ko‘plab metodlar mavjud.


# upper() - Harflarni katta qiladi

# lower() - Harflarni kichik qiladi

# title() - Har bir so‘z boshini katta qiladi

# capitalize() - Birinchi harfni katta qiladi

# replace() - Matnni almashtiradi

# strip() - Ortiqcha bo‘sh joylarni olib tashlaydi

# find() - Belgining o‘rnini topadi



#-------------------------------------------Operatori yordamida formatlash-------------------------------------------
#Bu usulda maxsus belgilar orqali o‘zgaruvchilar matnga joylashtiriladi.



# %s - String (matn)

# %d - Butun son

# %f - Haqiqiy son

# %.2f - Verguldan keyin 2 ta raqam



# a = "KiCHik"
# print(a.lower()) # ------ Harflarni kichik qiladi
# print(a.upper())    # ------ Harflarni katta qiladi
# print(a.title())    # ------ Har bir so‘z boshini katta qiladi
# print(a.capitalize())   # ------ Birinchi harfni katta qiladi
# print(a.swapcase())     # ------ 
# print(a.replace("a","*"))   # ------ Matnni almashtiradi
# print(a.replace("a","A",1))     # ------ Matnni almashtiradi
# print(a.strip())    # ------ Ortiqcha bo‘sh joylarni olib tashlaydi

# ortiqcha = "    new  year     "
# print("[" + ortiqcha + "]")
# print("[" + ortiqcha.strip() + "]")
# print("[" + ortiqcha.lstrip() + "]")
# print("[" + ortiqcha.rstrip + "]")


# print("anor,olma,uzum,nok" .split(","))
# "Umarbek" == "     Umarbek   "


#---------------------------------------Shartlar----------------------------------------





# --1-- isalnum()— Matn faqat harflar va raqamlardan iboratligini tekshiradi.
#Ichida bo'shliq yoki tinish belgilari bo'lsa,noto'g'ri (False) natija beradi.


# --2-- isalpha()— Matn faqat harflardan iborat kitob tekshiradi.Raqam yoki belgi bo'lsa,noto'g'ri dedi.

# --3-- isdigit()— Matn faqat standart raqamlardan iboratligini tekshiradi.

# --4-- raqamli()— Matn raqamlardan iboratligini tekshiradi,lekin isdigit'dan
#farqli o'laroq rim raqamlari yoki ko'rsatkichlari kabi maxsus raqamlarni ham imkoniga ega.

# --5-- ikkilik()— Matn faqat 0 dan 9 gacha bo'lgan oddiy o'nlik raqamlardan iborat bo'lgan tekshiradi.

# --6-- islower()— Matndagi barcha harflar kichik harfda yozilganini tekshiradi.

# --7-- isupper()- Matndagi barcha harflar katta harfda yozilganini tekshiradi.

# --8-- istal()— Matndagi har bir so'zning faqat birinchi harfi katta,qolganlari kichik harfda 
#tekshiradi (sarlavha ko'rinishi).

# --9-- isspace()— Matn faqat bo'lishlar,tab yoki yangi qatordan tarkib tekshiradi.

# --10-- identifikator()— Matn Python dasturlash tilida o'zgaruvchi nomi bo'lgan mezonlariga
#  mos kelishini tekshiradi (masalan,raqam bilan boshlanmagan va ularga tegishlisiz).

# --11-- chop etilishi mumkin()- Matndagi barcha asboblar ekranda ko'rin va chop etgan 
#yaroqli natijalar tekshiradi (yangi qatortashlash kabi yashiringa notog'ri natija beradi).



# if "2026".isdigit():
#     print(int("2026"))
# else:
#     print(int("int turida emas"))


# print("Kiber 5 guruh".isdigit()):

# kod = input("Pind Kod")
# if len(kod) == 4 and kod.isdigit():
#     print("Pin kod qabul qilindi")
# else:
#     print("Pin kod 4 raqamndan iborat bolishi kerak")



# print(chr(1114111))
# print(ord("1"))

# for i in range(12000,13000):
#     print(chr(i))
# print(ord("㋅")+1)


# print(ord("💻"))

# print("\U0001F680")  # 🚀
# print("\U0001F40B")  # 🐍
# 0
# print(ord("🚀"))    
# print(ord("🐍"))     




# ------------------------ 11. Matnda berilgan belgining barcha uchragan indekslarini chiqaring.
# matn = "salom dunyo, salom"
# belgi = "s"
# print(f"'{belgi}' belgisining indekslari")
# for i in range(len(matn)):
#     if matn[i] == belgi:
#         print(i)


# # ------------------------ 12. Matndagi katta va kichik harflar sonini topping.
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

# # ------------------------ 13. Matndagi barcha probellarni chiziq ( _) belgisiga bog'lanish.

# matn = "Python dasturlash tili juda qiziqarli"
# yangi_matn = matn.replace(" ", "_")
# print(yangi_matn)


# # ------------------------ 14. Matndagi barcha raqamlarni o'chirib, qolgan qiymatlardan yangi satr hosil qiling.
# matn = "Ozbekiston buyuk davlat 1-oktabr"
# yangi_matn = ""

# for belgi in matn:
#     if not belgi.isdigit():
#         yangi_matn += belgi

# print(yangi_matn)

# # ------------------------ 15. Matnning har bir so'zini bosh harf bilan yozing ( title()) va
# # natijani barcha harflari katta bo'lgan ko'rinish bilan birga chiqaring.

# matn = "python dasturlash tili"
# title_matn = matn.title()
# katta_matn = matn.upper()

# print(f"Title ko'rinishi: {title_matn}")
# print(f"Barcha harflari katta: {katta_matn}")

# # ------------------------ 16 Matnning registrini teskarisiga o'zgartiring ( swapcase()ni ishlatmasdan, sikl yordam).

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

# # ------------------------ 17. Matndagi har bir unli harfni *belgisiga almashtiring.


# matn = "salom dunyo"
# unlilar = "aeiouao'o'i"  # o'zbek/ingliz unlilari
# natija = ""

# for harf in matn:
#     if harf.lower() in unlilar:
#         natija += "*"
#     else:
#         natija += harf

# print(natija)



# # ------------------------ 18. Kiritilgan parol kuchliligini: kamida 8 ta belgi, kamida bitta katta harf,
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


# # ------------------------ 19. Elektron pochta manzili kiritiladi. Unda @belgisi va undan keyin .belgisi hamda manzil prolsiz borligini.

# email = input("Email manzilini kiriting: ")

# if "@" in email and "." in email and " " not in email:
#     # Nuqta @ dan keyin kelishini tekshirish uchun:
#     if email.find("@") < email.rfind("."):
#         print("Email manzili to'g'ri formatda.")
#     else:
#         print("Xatolik: '.' belgisi '@' dan keyin kelishi kerak.")
# else:
#     print("Xatolik: '@', '.' belgilari qatnashishi va probel bo'lmasligi kerak.")


# # ------------------------ 20 Sezar shifri: kbilan matnni ta siljitish shifrlang va qayta deshifrlang (kichik lotin harflari uchun).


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



# ------------------------ 21. Telefon telefon +998XXXXXXXXXko'rinishida kiritiladi.
#U +998bilan keyinni va qolgan 9 belgi raqam qayd etildi.

# telefon = "+998930794007"

# shart1 = telefon.startswith("+998")
# qolgan_qism = telefon[4:]
# shart2 = len(qolgan_qism) == 9 and qolgan_qism.isdigit()

# if shart1 and shart2:
#     print("Telefon raqami to'g'ri kiritildi.")
# else:
#     print("Telefon raqami formati xato!")

# ------------------------ 22. Fayl nomi kiritiladi. Uning kengaytmasini aniqlang 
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






# 4. Index nima?

# Javob: Ro‘yxatdagi elementning tartib raqami. Index 0 dan boshlanadi.

# 5. append() nima qiladi?

# Javob: Ro‘yxat oxiriga yangi element qo‘shadi.

# 6. insert() nima qiladi?

# Javob: Belgilangan indeksga yangi element qo‘shadi.

# 7. remove() nima qiladi?

# Javob: Berilgan qiymatni ro‘yxatdan o‘chiradi.

# 8. pop() nima qiladi?

# Javob: Elementni indeks bo‘yicha o‘chiradi. Indeks berilmasa, oxirgi elementni o‘chiradi.

# 9. clear() nima qiladi?

# Javob: Ro‘yxatdagi barcha elementlarni o‘chiradi.

# 10. copy() nima qiladi?

# Javob: Ro‘yxatning nusxasini yaratadi.

# 11. extend() nima qiladi?

# Javob: Boshqa ro‘yxat elementlarini mavjud ro‘yxatga qo‘shadi.

# 12. range() nima?

# Javob: Sonlar ketma-ketligini hosil qiladi.

# 34. append() matritsada nima qiladi?

# Javob: Matritsaga yangi satr yoki element qo‘shadi.

# 35. Transponirlash nima?

# Javob: Matritsaning satrlarini ustunlarga, ustunlarini esa satrlarga almashtirish.

# 36. split() nima qiladi?

# Javob: Matnni belgilangan ajratuvchi bo‘yicha qismlarga ajratib, ro‘yxat hosil qiladi.
# a = "salom,alik,xayr"print(a.split(","))



# Natija: ['salom', 'alik', 'xayr']

# 3. Stringlar (Matnlar)

# 37. String nima?

# Javob: Matnli ma'lumotlar turi. Python'da qo‘shtirnoq yoki birtirnoq ichida yoziladi.
# ism = "Abu".
# 38. String qanday belgilanadi?

# Javob: ' ' yoki " " yordamida.

# 39. upper() nima qiladi?

# Javob: Barcha harflarni katta harfga o‘zgartiradi.

# 40. lower() nima qiladi?

# Javob: Barcha harflarni kichik harfga o‘zgartiradi.

# 41. title() nima qiladi?

# Javob: Har bir so‘zning birinchi harfini katta qiladi.

# 42. capitalize() nima qiladi?

# Javob: Faqat matnning birinchi harfini katta qiladi.

# 43. swapcase() nima qiladi?

# Javob: Katta harflarni kichik, kichik harflarni katta qiladi.

# 44. replace() nima qiladi?

# Javob: Matndagi bir qiymatni boshqasiga almashtiradi.

# 45. strip() nima qiladi?

# Javob: Matn boshidagi va oxiridagi ortiqcha bo‘sh joylarni olib tashlaydi.

# 46. find() nima qiladi?

# Javob: Matndan belgi yoki so‘zni qidirib, birinchi indeksini qaytaradi. Topilmasa -1 qaytaradi.

# 47. rfind() nima qiladi?

# Javob: Belgining oxirgi uchragan indeksini topadi.

# 48. Slicing nima?

# Javob: Matn yoki ro‘yxatning ma'lum bir qismini ajratib olish.
# matn = "Python"print(matn[0:3])



# Natija: Pyt

# 49. [::-1] nima qiladi?

# Javob: Matnni teskari tartibda chiqaradi.

# 50. Palindrom nima?

# Javob: Oldidan ham, orqasidan ham bir xil o‘qiladigan so‘z.

# Misol: kiyik, non.

# 51. isalpha() nima qiladi?

# Javob: Matn faqat harflardan iboratligini tekshiradi.

# 52. isdigit() nima qiladi?

# Javob: Matn raqamlardan iboratligini tekshiradi.

# 53. isalnum() nima qiladi?

# Javob: Matn faqat harflar va raqamlardan iboratligini tekshiradi.

# 54. islower() nima qiladi?

# Javob: Harflarning kichik harfda ekanligini tekshiradi.

# 55. isupper() nima qiladi?

# Javob: Harflarning katta harfda ekanligini tekshiradi.

# 56. isspace() nima qiladi?

# Javob: Matn faqat bo‘sh joylardan iboratligini tekshiradi.

# 57. startswith() nima qiladi?

# Javob: Matn berilgan belgi yoki so‘z bilan boshlanishini tekshiradi.

# 58. endswith() nima qiladi?

# Javob: Matn berilgan belgi yoki so‘z bilan tugashini tekshiradi.

# 59. ord() nima qiladi?

# Javob: Belgining Unicode kodini qaytaradi.

# 60. chr() nima qiladi?

# Javob: Unicode kod orqali belgini chiqaradi.

# 4. Formatlash va qo‘shimcha tushunchalar
# 61. %s nima?

# Javob: Matnni formatlash uchun ishlatiladi.

# 62. %d nima?

# Javob: Butun sonni formatlash uchun ishlatiladi.

# 63. %f nima?

# Javob: Haqiqiy sonni formatlash uchun ishlatiladi.

# 64. %.2f nima?

# Javob: Verguldan keyin 2 ta raqam chiqaradi.

# 65. sep nima?

# Javob: print() ichidagi qiymatlar orasiga qanday belgi qo‘yilishini belgilaydi.
# print("Salom", "Dunyo", sep="-")



# Natija: Salom-Dunyo

# 66. end nima?

# Javob: print() oxirida nima chiqarilishini belgilaydi. Standart holatda yangi qatorga o‘tadi.

# 67. abs() nima qiladi?

# Javob: Sonning modulini, ya'ni musbat qiymatini qaytaradi.

# 68. any() nima qiladi?

# Javob: Berilgan elementlardan kamida bittasi rost bo‘lsa, True qaytaradi.


#ichki parametrlar


# class Salary:
#     def __init__(self, xodim_ism,salar=0,valyuta="0"):
#         self.x_i = xodim_ism
#         self.sal = salar
#         self.val = valyuta 

#     #10% oshgan xolat

#     def oshirish(self):
#         return 1.1*self.sal

#     def soliq(self):
#         return 0.12*self.sal

#     def hisobot(self):
#         print(f"""{self.x_i} bir oy davomida {self.sal} {self.val} oladi. oshgan oylik - {self.oshirish()} daromat soligi - {self.soliq()} """)
# ob1 = Salary("Abu", 800)
# print(ob1.oshirish())
# print(ob1.soliq())
# ob1.hisobot()



#kalkulyator clasnini yarating: qosh, kopaytir, bol modellari return self qilib,
# natija() metodi joriy qiymatni qaytarsin; nolga bolishda xabar chiqsin.


# class Kalkulyator:
#     def __init__(self, qiymat=0):
#         self.qiymat = qiymat
#     def qosh(self, son):
#         self.qiymat += son
#         return self
#     def kopaytir(self, son):
#         self.qiymat *= son
#         return self
#     def bol(self, son):
#         if son == 0:
#             print("Xatolik: nolga bolma kuchuk")
#             return self
#         self.qiymat /= son
#         return self
#     def natija(self):
#         return self.qiymat

# hisob = Kalkulyator(10)
# yakun = hisob.qosh(5).kopaytir(2).bol(3).natija()
# print("Natija:", yakun)

# hisob.bol(0)
# print("Joriy qiymat:", hisob.natija())

#robot yaratishni (x,y kordinatlar):
#yur(yonalish, qadam) metodi "yuqoriga", "pastga", "chapga", "
#o'nga" yonalishlarda xarakatlansin joylashuv() metodi kordinatlarini qaytarsin



# class Robot:
#     def __init__(self, x=0, y=0):
#         self.x = x
#         self.y = y
#     def harakat(self, yonalish, qadam):
#         if yonalish == "yuqoriga":
#             self.y += qadam
#         elif yonalish == "pastga":
#             self.y -= qadam
#         elif yonalish == "chapga":
#             self.x -= qadam
#         elif yonalish == "o'nga":
#             self.x += qadam
#         else:
#             print(f"Nomalum yonalish: {yonalish}")
#         return self
#     def joylashuv(self):
#         return (self.x, self.y)
# r = Robot()
# r.harakat("yuqoriga", 3).harakat("o'nga", 4).harakat("pastga", 1)
# print("Joriy koordinatalar:", r.joylashuv())



#matin classida tozalash(), kichik() va teskari() metodlarini 
#return self bilan yozing va ularni zanjir korinishida chiqaring


# class Matn:
#     def __init__(self, matn):
#         self.matn = matn
#     def tozalash(self):
#         self.matn.join(self.matn.split())
#         return self
#     def kichik(self):
#         self.matn = self.matn.lower()
#         return self
#     def teskari(self):
#         self.matn = self.matn[::-1]
#         return self
#     def natija(self):
#         return self.matn
# m = Matn("   OzbeKisTon   BUyuK   DavLAt   ")
# yakun = m.tozalash().kichik().teskari().natija()
# print(yakun)




#------------------------- 24-Noyabr mavzu Konsktruktor va dekonstruktor


# class Abu:
#     def __init__(s,ism,yosh):
#         s.i = ism
#         s.y = yosh
#     def malumot(s):
#         print(f"{s.i} va {s.y}")


# u1 = Abu("Karimjon",7)
# u2 = Abu("Ozodbek",13)
# u1.malumot()
# u2.malumot()

# print(type(u1).__name__)
# print(u1.__dict__)
# print(u2.__dict__)

# #isinstance(ob,C)

# class Talaba:
#     pass
# u3 = Talaba 
# print(isinstance(u3,Abu))
# print(id(u1))



#


# class Talaba:
#     soni = 0
#     def __init__(self,ism,yosh):
#         if yosh < 0:
#             print("Yosh manfiy bolmaydi 1 Bilan almashtirildi")
#             yosh = max(yosh,1)
#         self.yosh = yosh
#         self.ism = ism
#         Talaba.soni += 1 #nechta obyekt borligi xaqida ma'lumot beradi
#         print(f"{Talaba.soni} - obyekt konstruktor bilan yaratildi")

#     def __del__(self): #destruktor
#         Talaba.soni -= 1 #nechta obyekt borligi xaqida ma'lumot beradi

# t1 = Talaba("Abu",12)
# # print(t1.ism)
# t2 = Talaba("Ali",200)
# # print(t2.ism)
# t5 = Talaba("Vali",-4)
# print(Talaba.soni)
# # print(t3.ism)
# # print(Talaba.soni)




#6 Yosh classi konstruktoda yosh 0 dan 120 gacha bo'lmasa, 0 qiymati berilsin  va ogohlantirilsin 

# class Yosh:
#     def __init__(self, yosh):
#         if 0 <= yosh <= 120:
#             self.yosh = yosh
#         else:
#             self.yosh = 0
#             print("Ogohlantirish: yosh 0 dan 120 gacha bolishi kerak 0 qiymat berildi.")
# y1 = Yosh(25)
# y2 = Yosh(150)
# print(y1.yosh, y2.yosh)


#8 Parol classi konstruktorda parol uzunligi 8 dan kam bo'lsa, ishonchli atributi False bo'lsin 

# class Parol:
#     def __init__(self, qiymat):
#         self.qiymat = qiymat
#         self.ishonchli = len(qiymat) >= 8
# p1 = Parol("12345")
# p2 = Parol("XavfsizParol2026")
# print("p1 ishonchlimi:", p1.ishonchli)  #fols
# print("p2 ishonchlimi:", p2.ishonchli) #tru


#9 Kasr classi konstruktorda maxraj 0 bolsa xabar chiqarib, maxrajni 1 ga tenglashtirsin

# class Kasr:
#     def __init__(self,surat,maxraj):
#         self.surat = surat
#         if maxraj == 0:
#             print("Maxraj 0 bolishi mumkin emas, 1 ga tenglashtirildi.")
#             self.maxraj = 1
#         else:
#             self.maxraj = maxraj
# k1 = Kasr(3, 4)
# k2 = Kasr(5, 0)
# print(f"{k1.surat}/{k1.maxraj}") 
# print(f"{k2.surat}/{k2.maxraj}") 

#11 Xona classiga destruktor yozing: obyekt ochirilganda "Xona boshatildi" degan yozuv chiqsin. del yordamida tekshiring 

# class Xona:
#     def __init__(self, nomi):
#         self.nomi = nomi
#         print(f"{self.nomi} ochildi.")

#     def __del__(self):
#         print("Xona bo'shatildi")
# x = Xona("101-xona")
# del x 



#----------------------------------- TASHQI ROYHAT KIRGIZISH ---------------------------------------


# class Noto_gri:
#     def __init__(self, baholar[]): #XATO
#         self.baholar =  baholar
# a = Noto_gri()
# b = Noto_gri()
# a.baholar.append(5)
# print(b.baholar)


# class No_gri:
#     def __init__(self, baholar): #TO'G'RI
#         if baholar is None:
#            baholar = []
#         self.baholar = baholar
# a = No_gri()
# b = No_gri()
# a.baholar.append(5)
# print(b.baholar)


# UYGA VAZIFA  KAMIDA  5 TA MISOL 

# 1. Obyektning hayot sikli (yaratiladi -> ishlatiladi -> o'chiriladi)
# class Kitob:
#     def __init__(self, nomi):
#         self.nomi = nomi
#         print("Kitob yaratildi:", self.nomi)
#     def oqi(self):
#         print("Kitob o'qilyapti:", self.nomi)
#     def __del__(self):
#         print("Kitob o'chirildi:", self.nomi)
# k = Kitob("Python")
# k.oqi()
# del k


# # 2 va 3. Konstruktor (__init__) qachon va qanday ishlaydi?
# # Avval __new__ bo'sh obyekt ochadi keyin __init__ unga malumot soladi
# class Oquvchi:
#     def __new__(cls, ism):
#         print("1. Bo'sh obyekt ochildi")
#         return super().__new__(cls)
#     def __init__(self, ism):
#         print("2. Ism yozildi")
#         self.ism = ism

# o = Oquvchi("Ali")
# print("3. Tayyor:", o.ism)



# # 5. Parametrsiz, parametrli va standart qiymatli konstruktor
# class Bir:
#     def __init__(self):
#         self.x = 10 
# class Ikki:
#     def __init__(self, x):
#         self.x = x   
# class Uch:
#     def __init__(self, x=5):
#         self.x = x  
# print("5.", Bir().x, Ikki(20).x, Uch().x, Uch(30).x)


# # 7. Konstruktorda qiymatni tekshirish nima uchun kerak?
# # Notog'ri ma'lumot bilan obyekt ochilmasligi uchun
# class YoshTekshir:
#     def __init__(self, yosh):
#         if yosh < 0:
#             print("7. Yosh manfiy bolmaydi, 0 qilindi")
#             self.yosh = 0
#         else:
#             self.yosh = yosh
# y = YoshTekshir(-5)
# print("7. Natija:", y.yosh)


# # 8. Nima uchun baholar=[] yozish xato?
# # Chunki hamma obyekt bitta umumiy ro'yxatni ishlatib qo'yadi
# class XatoSinf:
#     def __init__(self, baholar=[]):
#         self.baholar = baholar
# class TogriSinf:
#     def __init__(self, baholar=None):
#         if baholar is None:
#             self.baholar = []
#         else:
#             self.baholar = baholar
# x1 = XatoSinf()
# x2 = XatoSinf()
# x1.baholar.append(5)
# print("Xato usulda x2 ham ozgardi:", x2.baholar)
# t1 = TogriSinf()
# t2 = TogriSinf()
# t1.baholar.append(5)
# print("Tog'ri usulda t2 ozgarmadi:", t2.baholar)


# # 9 va 10. Destruktor (__del__) va del nomni o'chiradimi yoki obyektni?
# # del avval nomni o'chiradi. Boshqa nom qolmasa, obyekt o'chadi
# class Fayl:
#     def __init__(self, nomi):
#         self.nomi = nomi

#     def __del__(self):
#         print("Fayl o'chirildi:", self.nomi)
# f1 = Fayl("rasm.png")
# f2 = f1  
# del f1 
# print("f1 o'chdi, f2 hali bor:", f2.nomi)
# del f2 


# # 12. Nechta obyekt borligini sanash
# class Odam:
#     soni = 0

#     def __init__(self, ism):
#         self.ism = ism
#         Odam.soni += 1

#     def __del__(self):
#         Odam.soni -= 1

# a1 = Odam("Vali")
# a2 = Odam("Sardor")
# print("12. Hozir bor:", Odam.soni)
# del a1
# print("12. Biri o'chgandan keyin:", Odam.soni)




# class Talaba:
#     sanoq = 0
#     def __init__(self, ism , ball): #konstruktor
#         self.ism = ism 
#         self.ball = ball
#         Talaba.sanoq += 1

#     # Obyekt metodi
#     def info(self):
#         print(self.ism, self.ball)
    
#     # Class metodi
#     @classmethod
#     def malumot(cls):
#         print(cls.sanoq)
#     # Statik metod
#     @staticmethod
#     def otdimi(ball):
#         return ball >= 60
    
# t1 = Talaba("Abduvali",78)
# t2 = Talaba("Vali",57)

# t1.info() # Obyekt metod
# Talaba.malumot() # Class metod
# print(Talaba.otdimi(t1.ball)) # Statik metod






# ------------------------------------------- VAZIFA --------------------------------------------


#Mahsulot classida yaratilgan mahsulotlar soni va ularning umumiy narxini class
#xususiyatlarida yig'ib boring.
# class Mahsulot:
#     jami_soni = 0
#     umumiy_narx = 0
#     def __init__(self, nom, narx):
#         self.nom = nom
#         self.narx = narx
#         Mahsulot.jami_soni += 1
#         Mahsulot.umumiy_narx += narx
# m1 = Mahsulot("Kitob", 45000)
# m2 = Mahsulot("Daftar", 12000)
# m3 = Mahsulot("Ruchka", 5000)
# print("Yaratilgan mahsulotlar soni:", Mahsulot.jami_soni)  
# print("Mahsulotlarning umumiy narxi:", Mahsulot.umumiy_narx) 



#Umumiy ro'yxat xatosini (class xususiyati ro'yxat bo'lganda) ko'rsating va uni
#obyekt xususiyatiga o'tkazib to'g'rilang.

# class Mahsulot:
#     xususiyatlar = []
#     def __init__(self, nom):
#         self.nom = nom
# m1 = Mahsulot("Noutbuk")
# m2 = Mahsulot("Telefon")
# m1.xususiyatlar.append("SSD")
# print(m1.xususiyatlar)  
# print(m2.xususiyatlar) 

#4.2. getattr, setattr, hasattr, delattr
#Talaba obyektining foydalanuvchi kiritgan nomdagi xususiyatini getattr( bilan
#chiqaring; yo'q bo'lsa, "Topilmadi" deb chiqaring.

# class Talaba:
#     def __init__(self, ism, yosh, kurs):
#         self.ism = ism
#         self.yosh = yosh
#         self.kurs = kurs
# talaba = Talaba("Ali", 20, 3)
# xususiyat_nomi = input("Qaysi xususiyatni ko'rmoqchisiz? ").strip()
# qiymat = getattr(talaba, xususiyat_nomi, "Topilmadi")
# print(qiymat)



#Lug'atdagi barcha kalit-qiymatlarni setattr( yordamida obyekt xususiyatlariga aylantiring 

# class Talaba:
#     def __init__(self, ism):
#         self.ism = ism
# talaba = Talaba("Madina")
# malumotlar = {
#     "yosh": 20,"kurs": 3,"fakultet":"Dasturiy injiniring","stipendiya": True,
# }

# for kalit, qiymat in malumotlar.items():
#     setattr(talaba, kalit, qiymat)

# print(talaba.ism)      
# print(talaba.yosh)     
# print(talaba.kurs)     
# print(talaba.fakultet)  
# print(vars(talaba)) 



# Obyektda "telefon" xususiyati bo'lmasa, hasattr( bilan tekshirib, uni go'shing.

# class Talaba:
#     def __init__(self, ism, kurs):
#         self.ism = ism
#         self.kurs = kurs
# talaba = Talaba("Zarina", 2)
# if not hasattr(talaba, "telefon"):
#     setattr(talaba, "telefon", "+998901234567")
# print(talaba.telefon) 
# print(vars(talaba))    


#Obyektning barcha xususiyatlarini vars( yordamida "nom: qiymat" ko'rinishida
#chigaring.

# class Talaba:
#     def __init__(self, ism, yosh, kurs):
#         self.ism = ism
#         self.yosh = yosh
#         self.kurs = kurs
# talaba = Talaba("Sardor", 21, 3)
# for nom, qiymat in vars(talaba).items():
#     print(f"{nom}: {qiymat}")


#Parol classiga kuchli_mi(parol) statik metodini yozing va konstruktorda undan foydalaning
















#------------------------------------ 3 - Dekabr -----------------------------



# class Daromat:
#     def __init__(self, ism, maosh):
#         self.ism = ism  # public
#         self._maosh = maosh

#     def _soliq(self):  # protected
#         return self._maosh * 0.12

#     def qolga_tegadi(self):  # public metod
#         return self._maosh - self._soliq()


# x = Daromat("Abu", 10000000)
# print(x._soliq())
# print(x.qolga_tegadi())
# print(x._maosh)
# x._maosh = 2000
# print(x._maosh)


# class Foydalanuvchi:
#     def __init__(self, login, parol):
#         self.login = login
#         self.__parol = parol
# u = Foydalanuvchi("Abu","qwerty123")
# print(vars(u))
# print(hasattr(u , "_Foydalanuvchi__paroli"))
# u._Foydalanuvchi__paroli = "HELLO"
# print(u.__dict__)
# #ClassNomi__private




# class Hayvon:
#     def __init__(self, nom ):
#         self._nom = nom 

# class It(Hayvon):
#     def ovoz(self):
#         return f"{self._nom}: Vov!"
# print(It("Ali").ovoz())



#1
# class Kitob:
#     def __init__(self, nomi, muallif, inventar_raqam):
#         self.nomi = nomi 
#         self.muallif = muallif  
#         self._inventar_raqam = inventar_raqam  
#     def malumot(self):
#         print(f"Kitob: {self.nomi}, Muallif: {self.muallif}, Inventar: {self._inventar_raqam}")
# k = Kitob("Maktab seryali", "Abdurahmon aka", "XM-001")
# k.malumot()

# #2

# class Mahsulot:
#     def __init__(self, nomi, narx):
#         self.nomi = nomi
#         self._narx = narx  
#     def _qqs(self): 
#         return self._narx * 0.12
#     def toliq_narx(self): 
#         return self._narx + self._qqs()
# m = Mahsulot("Noutbuk", 8000000)
# print("Toliq narx:", m.toliq_narx())

# #3

# class Mahsulot:
#     def __init__(self, narx):
#         self._narx = narx
# m = Mahsulot(50000)
# m._narx = -10000
# print("O'zgartirilgan _narx:", m._narx)

# #4

# class Talaba:
#     def __init__(self, ism, guruh):
#         self.ism = ism
#         self._guruh = guruh  
#     def tanishtir(self):  
#         print(f"Men {self.ism}, {self._guruh}-guruh talabasiman.")
# t = Talaba("Azizbek", "18")
# t.tanishtir()

# #5

# class Avtomobil:
#     def __init__(self, nomi, probeg=0):
#         self.nomi = nomi
#         self._probeg = probeg 

#     def yur(self, km): 
#         if km > 0:
#             self._probeg += km
#             print(f"{self.nomi} {km} km yurdi. Jami probeg: {self._probeg} km")
#         else:
#             print("Masofa musbat son boglishi kerak.")
# a = Avtomobil("Cobalt", 12000)
# a.yur(150)
# a.yur(50)

# #6

# class Foydalanuvchi:
#     def __init__(self, login, parol):
#         self.login = login
#         self.__parol = parol  
# f = Foydalanuvchi("Abu_2026", "maxfiy123")
# print(f.__dict__)


# #7

# class Foydalanuvchi:
#     def __init__(self, login, parol):
#         self.login = login
#         self.__parol = parol
# f = Foydalanuvchi("Abu_2026", "maxfiy123")
# print("f.__parol mavjudmi", hasattr(f, "__parol")) 
# print("f._Foydalanuvchi__parol mavjudmi", hasattr(f, "_Foydalanuvchi__parol"))
# print("Qiymati:", getattr(f, "_Foydalanuvchi__parol"))


# #8
# class Hayvon:
#     def __init__(self, nom):
#         self._nom = nom  
# class Mushuk(Hayvon):
#     def __init__(self, nom):
#         super().__init__(nom)
#     def ovoz(self):
#         print(f"{self._nom} Miyov!")
# m = Mushuk("Mosh")
# m.ovoz()

# #9
# class Xodim:
#     def __init__(self, id_raqam, maosh):
#         self.__id = id_raqam  
#         self._maosh = maosh
# class Menejer(Xodim):
#     def tekshir(self):
#         print("Maosh:", self._maosh)       
#         print("ID:", self._Xodim__id)      
# m = Menejer(101, 7000000)
# m.tekshir()









# ---------------------------- 9 - dekabr -----------------------

# #pythonda vorislik mavzusi 

# # class Shaxs:
# #     def __init__(self, ism, yosh):
# #         self.ism = ism
# #         self.yosh = yosh

# #     def tanishtir(self):
# #         return f"Men {self.ism}, {self.yosh} yoshdaman"

# # class Talaba(Shaxs):
# #     def tanishtir_kuchli(self):
# #         return "Barchasi bor"
# #     # pass
# # t = Talaba("Abu", 19)
# # print(t.tanishtir())
# # print(t.tanishtir_kuchli())





# class Shaxs:
#     def __init__(self, ism, yosh):
#         self.ism = ism
#         self.yosh = yosh

#     def tanishtir(self):
#         return f"Men {self.ism}, {self.yosh} yoshdaman"

# class Talaba(Shaxs):
#     def __init__(self, ism, yosh, kurs):
#         super().__init__(ism, yosh)
#         self.kurs = kurs

#     def malumot(self):
#         return f"{super().tanishtir()}, {self.kurs}-kursman"
    
#     def tanishtir(self):
#         return f"yangi metod qoshildi"
    
# t = Talaba("Abu", 19)
# print(t.malumot())
# print(t.tanishtir())



#1
class Transport:
    def __init__(self, nom, tezlik):
        self.nom = nom
        self.tezlik = tezlik

class Velosiped(Transport):
    pass

velosiped = Velosiped("Trek", 25)
print("Nomi:", velosiped.nom)
print("Tezligi:", velosiped.tezlik)
print("Barcha atributlar:", velosiped.__dict__)
print("nom atributi bormi", hasattr(velosiped, "nom"))
print("tezlik atributi bormi", hasattr(velosiped, "tezlik"))



#2
class Qurilma:
    def __init__(self, brend, model):
        self.brend = brend
        self.model = model
    def malumot(self):
        return f"{self.brend} {self.model}"
class Telefon(Qurilma):
    def qongiroq_qil(self, raqam):
        return f"{self.malumot()} orqali {raqam} raqamiga qongiroq qilyapmiz"
class Noutbuk(Qurilma):
    def kod_yoz(self, til):
        return f"{self.malumot()} da {til} tilida kod yozyapman"
tel = Telefon("Samsung", "Galaxy S24")
nout = Noutbuk("Lenovo", "qanaqadir")
print(tel.malumot())
print(tel.qongiroq_qil("+998 93 079 40 07"))

print(nout.malumot())
print(nout.kod_yoz("Python"))

#3

class Xodim:
    def __init__(self, ism, maosh):
        self.ism = ism
        self.maosh = maosh
class Dasturchi(Xodim):
    def __init__(self, ism, maosh, til):
        super().__init__(ism, maosh) 
        self.til = til
d = Dasturchi("Abu", 1500, "Python")
print(d.ism) 

#4
class Mahsulot:
    def __init__(self, nomi, narx):
        self.nomi = nomi
        self.narx = narx
class Oziq_ovqat(Mahsulot):
    def __init__(self, nomi, narx, muddat):
        super().__init__(nomi, narx)
        self.muddat = muddat
    def malumot(self):
        return f"Oziq-ovqat: {self.nomi}, Narxi: {self.narx}, Skidkada: {self.muddat}"
class Kiyim(Mahsulot):
    def __init__(self, nomi, narx, olcham):
        super().__init__(nomi, narx)
        self.olcham = olcham
    def malumot(self):
        return f"Kiyim: {self.nomi}, Narxi: {self.narx}, O'lchami: {self.olcham}"
sut = Oziq_ovqat("Sut", 12000, "7 kun")
futbolka = Kiyim("Futbolka", 85000, "L")
print(sut.malumot())
print(futbolka.malumot())
