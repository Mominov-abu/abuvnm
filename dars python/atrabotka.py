




# ---------------- 27.10.2026 -------------- Kop olchovli massivlar va matritsalar bilan ishlash 





# # 4.1. Matritsa yaratish va chiqarish
# #1 Savol: m x n o‘lchamli matritsani 1 dan boshlab ketma-ket sonlar 
# # bilan to‘ldiring va jadval ko‘rinishida chiqaring.

# m = int(input("Qatorlar soni (m): "))
# n = int(input("Ustunlar soni (n): "))
# A = []
# son = 1
# for i in range(m):
#     qator = []
#     for j in range(n):
#         qator.append(son)
#         son += 1
#     A.append(qator)

# print("Hosildor matritsa:")
# for qator in A:
#     for x in qator:
#         print(f"{x:4}", end="")
#     print()


# #2 Savol: m x n o‘lchamli matritsani foydalanuvchidan kiriting 
# # va har bir elementni 4 belgilik kenglikda chiqaring.

# m = int(input("Qatorlar soni (m): "))
# n = int(input("Ustunlar soni (n): "))
# A = []
# for i in range(m):
#     qator = []
#     for j in range(n):
#         qiymat = int(input(f"A[{i}][{j}] = "))
#         qator.append(qiymat)
#     A.append(qator)

# print("Matritsa (kengligi 4):")
# for qator in A:
#     for x in qator:
#         print(f"{x:4}", end="")
#     print()


# #3 Savol: [[0] * n] * m usulining xatosini ko‘rsatuvchi dastur yozing va uni to‘g‘ri usul bilan tuzating.

# m = 3
# n = 4
# xato = [[0] * n] * m
# xato[0][0] = 5
# print("Xato usul:")
# for qator in xato:
#     print(qator)

# togri = [[0] * n for i in range(m)]
# togri[0][0] = 5
# print("Tog'ri usul:")
# for qator in togri:
#     print(qator)

# #4 Savol: Har bir elementi A[i][j] = i + j formulasi bilan hisoblanadigan 5 x 5 matritsa hosil qiling.
# A = []
# for i in range(5):
#     qator = []
#     for j in range(5):
#         qator.append(i + j)
#     A.append(qator)

# for qator in A:
#     for x in qator:
#         print(f"{x:4}", end="")
#     print()


# #5 Savol: Bir o‘lchovli ro‘yxatni (masalan, 12 ta element) 3 x 4 o‘lchamli matritsaga aylantiring.

# a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
# m = 3
# n = 4
# A = []
# idx = 0
# for i in range(m):
#     qator = []
#     for j in range(n):
#         qator.append(a[idx])
#         idx = idx + 1
#     A.append(qator)
# for qator in A:
#     print(qator)


# #4.4. Amaliy masalalar
# #17-masala
# #Savol: Guruh jurnali (talabalar × fanlar) berilgan:
# #har bir talabaning o‘rtacha bahosi, har bir fan bo‘yicha o‘rtacha baho va eng yaxshi talabani aniqlang.

# jurnal = [
#     [5, 4, 5],
#     [3, 4, 4],
#     [5, 5, 5],
#     [4, 3, 4]
# ]
# m = len(jurnal)
# n = len(jurnal[0])
# eng_yaxshi = 0
# eng_ort = 0
# for i in range(m):
#     ort = sum(jurnal[i]) / n
#     print(f"{i}-talaba o'rtachasi: {ort:.2f}")
#     if ort > eng_ort:
#         eng_ort = ort
#         eng_yaxshi = i
# for j in range(n):
#     s = 0
#     for i in range(m):
#         s = s + jurnal[i][j]
#     print(f"{j}-fan o'rtachasi: {s / m:.2f}")
# print("Eng yaxshi talaba:", eng_yaxshi)

# #18-masala
# #Savol: Haftalik harorat jadvali
# #(7 kun × 4 o‘lchov) berilgan: har kunning o‘rtacha harorati va haftaning eng issiq kunini toping.

# harorat = [
#     [10, 14, 16, 12],
#     [11, 15, 18, 13],
#     [12, 17, 22, 15],
#     [9, 13, 15, 11],
#     [10, 16, 19, 14],
#     [13, 18, 21, 16],
#     [11, 15, 17, 12]
# ]
# eng_issiq_kun = 0
# eng_ort = sum(harorat[0]) / len(harorat[0])
# for i in range(len(harorat)):
#     ort = sum(harorat[i]) / len(harorat[i])
#     print(f"{i}-kun o'rtacha harorati: {ort:.2f}")
#     if ort > eng_ort:
#         eng_ort = ort
#         eng_issiq_kun = i
# print("Eng issiq kun:", eng_issiq_kun)



# #19-masala
# #Savol: Kinoteatr zali (qatorlar × o‘rindiqlar, 0 — bo‘sh, 1 — band) berilgan: bo‘sh o‘rindiqlar
# #soni va eng ko‘p bo‘sh o‘rinli qatorni toping; foydalanuvchi tanlagan o‘rinni band qiling.

# zal = [
#     [0, 1, 0, 0],
#     [0, 0, 0, 1],
#     [1, 1, 0, 1]
# ]
# bosh_soni = 0
# eng_kop_qator = 0
# eng_kop_bosh = -1
# for i in range(len(zal)):
#     qator_bosh = 0
#     for j in range(len(zal[i])):
#         if zal[i][j] == 0:
#             bosh_soni = bosh_soni + 1
#             qator_bosh = qator_bosh + 1
#     if qator_bosh > eng_kop_bosh:
#         eng_kop_bosh = qator_bosh
#         eng_kop_qator = i
# print("Jami bo'sh orinlar:", bosh_soni)
# print("Eng ko'p bosh orinli qator:", eng_kop_qator)
# q = int(input("Qatorni tanlang: "))
# o = int(input("Orindiqni tanlang: "))
# if zal[q][o] == 0:
#     zal[q][o] = 1
#     print("Joy band qilindi")
# else:
#     print("Bu joy band")
# for qator in zal:
#     print(qator)



# #20-masala
# #Savol: Do‘kon filiallari bo‘yicha oylik savdo jadvali (filiallar × oylar) berilgan:
# #har bir filialning yillik savdosi va eng ko‘p savdo bo‘lgan oyni toping.

# savdo = [
#     [10, 12, 11, 14, 15, 13, 16, 17, 15, 18, 20, 25],
#     [8, 9, 10, 11, 12, 13, 14, 15, 14, 16, 18, 22],
#     [12, 13, 15, 14, 16, 17, 18, 19, 17, 20, 22, 28]
# ]
# for i in range(len(savdo)):
#     print(f"{i}-filial yillik savdosi: {sum(savdo[i])}")
# eng_kop_oy = 0
# eng_oy_sum = 0
# for j in range(12):
#     oy_yigindi = 0
#     for i in range(len(savdo)):
#         oy_yigindi = oy_yigindi + savdo[i][j]
#     if oy_yigindi > eng_oy_sum:
#         eng_oy_sum = oy_yigindi
#         eng_kop_oy = j
# print("Eng ko'p savdo bo'lgan oy indeksi:", eng_kop_oy)








# ---------------- 3.11.2026 --------------





# #1
# A = [
#     [1, 2, 3],
#     [4, 5, 6]
# ]
# B = [
#     [7, 8],
#     [9, 10],
#     [11, 12]
# ]
# C = []
# for i in range(len(A)):
#     yangi_qator = []
#     for j in range(len(B[0])):
#         s = 0
#         for k in range(len(B)):
#             s = s + A[i][k] * B[k][j]
#         yangi_qator.append(s)
#     C.append(yangi_qator)
# for qator in C:
#     print(qator)




# #2 
# uch = []
# for i in range(2):
#     qator = []
#     for j in range(3):
#         ustun = []
#         for k in range(2):
#             qiymat = 2 * i + 3 * j + 4 * k + 1
#             ustun.append(qiymat)
#         qator.append(ustun)
#     uch.append(qator)

# for i in range(len(uch)):
#     print(f"{i}-blok:")
#     for qator in uch[i]:
#         print("  ", qator)






# ---------------- 17.11.2026 -------------- Class va obyektlar bilan ishlash






#4.1. Class e'lon qilish va obyekt yaratish
#1-masala
#Savol: Mashina classini yarating: marka, model va yil atributlari bo‘lsin.
#Ikkita obyekt yaratib, ma'lumotlarini chiqaring.

# class Mashina:
#     def __init__(self, marka, model, yil):
#         self.marka = marka
#         self.model = model
#         self.yil = yil

# m1 = Mashina("Chevrolet", "Coblt", 2023)
# m2 = Mashina("Chevrolet", "Jentra", 2022)
# print(m1.marka, m1.model, m1.yil)
# print(m2.marka, m2.model, m2.yil)


#2-masala
#Savol: Bo‘sh Hayvon classini yarating va obyektiga tashqaridan nom va tur atributlarini qo‘shing

# class Hayvon:
#     pass

# h = Hayvon()
# h.nom = "Mushuk"
# h.tur = "uy hayvoni"
# print(h.nom,  h.tur)


#3-masala
#Savol: Talaba classidan uchta obyekt yarating va ularning ismlarini bitta qatorda chiqaring


# class Talaba:
#     def __init__(self, ism):
#         self.ism = ism
# t1 = Talaba("Ali")
# t2 = Talaba("Vali")
# t3 = Talaba("Sardor")
# print(t1.ism, t2.ism, t3.ism)


#4-masala
#Savol: Shahar classini yarating (nomi, aholi soni). 
#Obyekt yaratib, type() va isinstance() natijalarini chiqaring.

# class Shahar:
#     def __init__(self, nomi, aholi):
#         self.nomi = nomi
#         self.aholi = aholi

# sh = Shahar("Toshkent", 6000000)
# print(sh.nomi, sh.aholi)
# print(type(sh))
# print(isinstance(sh, Shahar))



#5-masala
#Savol: Kitob classidan yaratilgan obyektning __dict__ atributini chiqaring.

# class Kitob:
#     def __init__(self, nomi, muallif):
#         self.nomi = nomi
#         self.muallif = muallif
# k = Kitob("Qiz sanotasi", "Mominov Abu")
# print(k.__dict__)



#6-masala
#Savol: Tortburchak classini yarating (eni, boyi). Yuza va perimetrni chiqaruvchi metodlar qo‘shing.

# class Tortburchak:
#     def __init__(self, eni, boyi):
#         self.eni = eni
#         self.boyi = boyi
#     def yuza(self):
#         print("Yuza:", self.eni * self.boyi)
#     def perimetr(self):
#         print("Perimetr:", 2 * (self.eni + self.boyi))
# t = Tortburchak(4, 6)
# t.yuza()
# t.perimetr()


#7-masala
#Savol: Doira classiga radiusni ikki marta oshiruvchi metod qo‘shing va natijani tekshiring.

# class Doira:
#     def __init__(self, radius):
#         self.radius = radius
#     def ikki_marta_oshir(self):
#         self.radius = self.radius * 2
# d = Doira(5)
# print("Avvalgi radius:", d.radius)
# d.ikki_marta_oshir()
# print("Keyingi radius:", d.radius)


#8-masala
#Savol: Talaba classiga tanishtir() metodini qo‘shing:
#u "Ism: ..., Kurs: ..." ko‘rinishida ma'lumot chiqarsin.

# class Talaba:
#     def __init__(self, ism, kurs):
#         self.ism = ism
#         self.kurs = kurs
#     def tanishtir(self):
#         print(f"Ism: {self.ism}, Kurs: {self.kurs}")
# t = Talaba("Jasur", 2)
# t.tanishtir()






# ---------------- 18.11.2026 -------------- 


# 18-noyabr
# parametrli metod 
# class talaba:
#     def __init__(self,ism):
#         self.ism = ism
#         self.baholar=[]
#     def baho_qosh(self,baho):  # parametrli metod
#         self.baholar.append(baho)
#     def ortacha(self):
#         if len(self.baholar) == 0:
#             return 0
#         return sum (self.baholar) / len(self.baholar)
# t = talaba("ali")
# t.baho_qosh(5)
# t.baho_qosh(baho=5) 
# print(t.baholar,t.ortacha())

# # topshiriq: Kutubxona classiga kitob_qosh(nomi)
# # va kitob_bormi(nomi) metodlarini yozing



# class kutubxona:
#     def __init__(self, nomi):
#         self.nomi = nomi
#         self.kitoblar = []
#     def kitob_qosh(self, nomi):
#         self.kitoblar.append(nomi)
#     def kitob_bormi(self, nomi):
#         if nomi in self.kitoblar:
#             return "Kitob bor"
#         else:
#             return "Kitob yoq"
# k = kutubxona("Python")
# k.kitob_qosh("Matematika")
# k.kitob_qosh("Fizika")

# print(k.kitoblar, k.kitob_bormi("Fizika"))

# class Talaba:
#     def __init__(self,ism,baholar):
#         self.ism = ism
#         self.baholar = baholar
#     def ortiqcha(self):
#         return sum(self.baholar) / len(self.baholar)
#     def holat(self):
#         if self.ortiqcha() >= 4.5:
#             return " Alochi"
#         return "oddiy"
#     def hisobot(self):
#         print(f"{self.ism}: {self.ortacha():.1f}({self.holat()})")
#         k1= Talaba("Ali",[5,5,4,5])  #Ali 4.7 (A'lochi)
#         k1.hisobot()

# # 12. Talaba classida ortacha () metodidan foydalanadigan stipendiya ()
# # metodini yozing (o'rtacha >= 4 bo'lsa stipendiya beriladi)
# # 16. vaqt classini yarating (soat,minut):
# # minut_qosh(n) metodini minutlar 60 dan oshsa soatga qoshilsin 

# class talaba:
#     def __init__(self, ism):
#         self.ism = ism
#         self.baholar = []
#     def baho_qosh(self, baho):
#         self.baholar.append(baho)
#     def ortacha(self):
#         if len(self.baholar) == 0:
#             print(0)
#         else:
#             print(sum(self.baholar) / len(self.baholar))
#     def stipendiya(self):
#         if self.ortacha() >= 4:
#             print("Stipendiya bor")
#         else:
#             print("Stipendiya yoq")
# t = talaba("ali")
# t.baho_qosh(5)
# t.baho_qosh(4)
# print(t.baholar)
# t.ortacha()
# t.stipendiya()







# ---------------- 02.12.2026 -------------- baxolash bolgan 
#Inkapsulyatsiya tamoyilini qo'llash mavzusiga bag'ishlangan o'quv materiali.




# # # Inkapsulatsiya
# # # public -ochiq
# # # protected - tekshirib ximoyalangan (for programmers)
# # # private - yopiq (for nobody)

# # class Hisob:
# #     def __init__(self, balans):
# #         self.balans = balans # public
 
# # h = Hisob(1000)
# # h.balans = -5000           # hech qanday tekshiruvsiz
# # print(h.balans)            # -5000 — mantiqan noto'g'ri holat

# # class Hisob:
# #     def __init__(self, balans):
# #         self.__balans = balans     # private
 
# #     def balans(self):              # o'qish uchun ochiq metod
# #         return self.__balans
 
# # h = Hisob(1000)
# # print(h.balans())                  # 1000
# # # print(h.__balans)             #  -> AttributeError


# class Hisob:
#     def __init__(self, balans=0):
#         self.__balans = 0
#         if balans > 0:
#             self.kiritish(balans)
 
#     def kiritish(self, summa):
#         if summa > 0:
#             self.__balans += summa
#             return True
#         print("Summa musbat bo'lishi kerak")
#         return False
 
#     def yechish(self, summa):
#         if 0 < summa <= self.__balans:
#             self.__balans -= summa
#             return True
#         print("Mablag' yetarli emas yoki summa noto'g'ri")
#         return False
 
#     def balans(self):
#         return self.__balans
 
# h = Hisob(1000)
# h.yechish(5000)            # Mablag' yetarli emas yoki summa noto'g'ri
# h.kiritish(-200)           # Summa musbat bo'lishi kerak
# h.yechish(300)
# print(h.balans())          # 700
# print(h.__balans)

# class Hisob:
#     def __init__(self, ism, balanc):
#         self._ism = ism  # protected
#         self.__balanc = balanc # private

#     def hisob(self):
#         print(self._ism, self.__balanc)
# h1 = Hisob("Elyor", 10000)
# print(h1._ism)
# h1._ism = "Fatxulla"
# print(h1._ism)
# print(h1.__balanc)
