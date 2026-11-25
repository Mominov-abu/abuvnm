# # -------------------------------- 25 Noyabr  :Baxolash
# # 4 Shahar classini yarating (nomi, aholi soni). Obyekt yaratib, typel va isinstance(
# #natijalarini chigaring.

# class Shahar:
#   def __init__(self, nomi, aholi_soni):
#     self.nomi = nomi
#     self.aholi_soni = aholi_soni


# shahar1 = Shahar("Toshkent", 3000000)

# print(type(shahar1))
# print(isinstance(shahar1, Shahar))


# # 5 Kitob classidan yaratilgan obyektning_dict atributini chigaring.

# class Kitob:
#   def __init__(self, nomi, muallif, sahifa_soni):
#     self.nomi = nomi
#     self.muallif = muallif
#     self.sahifa_soni = sahifa_soni


# kitob1 = Kitob("O'tkan kunlar", "Abdulla Qodiriy", 320)

# print(kitob1.__dict__)


# # 4 Matn classiga unlilar soni() va sozlar soni() metodlarini yozing.

# class Matn:
#   UNLILAR = "aeiouoo'aieouyAEIOUOO'AIEOUY"

#   def __init__(self, matn):
#     self.matn = matn

#   def unlilar_soni(self):
#     return sum(1 for belgi in self.matn if belgi in self.UNLILAR)

#   def sozlar_soni(self):
#     return len(self.matn.split())


# m = Matn("Salom dunyo, Python juda qiziqarli!")
# print("Unlilar soni:", m.unlilar_soni())
# print("So'zlar soni:", m.sozlar_soni())

# # 5 Sana classini yarating (kun, oy, yil): format0 metodi "KK.OO.YYYY"
# #ko'rinishida satr gaytarsin.
# class Sana:
#   def __init__(self, kun, oy, yil):
#     self.kun = kun
#     self.oy = oy
#     self.yil = yil

#   def format(self):
#     return f"{self.kun:02d}.{self.oy:02d}.{self.yil:04d}"

# sana1 = Sana(5, 9, 2026)
# print(sana1.format()) 


# # 11 Xona classiga destruktor yozing: obyekt o'chirilganda "Yona bo'shatildi"
# #chiqsin. del vordamida tekshiring.

# class Xona:
#   def __init__(self, nomi):
#     self.nomi = nomi

#   def __del__(self):
#     print("Xona bo'shatildi")

# x = Xona("101-xona")
# del x


# #12 Bitta obyektga ikkita nom bering. del bilan birinchi nomni o'chirganda va
# #ikkinchisini o'chirganda nima bo'lishini ko'rsating
# class Xona:

#   def __init__(self, nomi):
#     self.nomi = nomi

#   def __del__(self):
#     print(f"{self.nomi} bo'shatildi")

# a = Xona("Majlislar zali")
# b = a  
# print("Birinchi nomni (a) o'chiramiz:")
# del a 
# print("Ikkinchi nomni (b) o'chiramiz:")
# del b 


# # 13 O'zgaruvchiga yangi obyekt tayinlanganda eski obyektning destruktori
# #chagirilishini ko'rsating.
 
# class Xona:
#   def __init__(self, nomi):
#     self.nomi = nomi
#   def __del__(self):
#     print(f"Eski obyekt ({self.nomi}) o'chirildi")

# x = Xona("Birinchi xona")
# x = Xona("Ikkinchi xona") 
# print("Dastur oxiri")


# #14 Funksiya ichida yaratilgan obyektning destruktori funksiya tugaganda
# #chagirilishini ko'rsating.
# class Xona:

#   def __init__(self, nomi):
#     self.nomi = nomi

#   def __del__(self):
#     print(f"Funksiya ichidagi {self.nomi} o'chirildi")

# def vaqtinchalik_xona():
#   x = Xona("Vaqtinchalik xona")
#   print("Funksiya ichida..")

# vaqtinchalik_xona()
# print("Funksiya tugadi")

# # 15 Sessiya classining konstruktori "Kirish: <login>", destruktori "Chiqish: «login>"
# #xabarini chigarsin. Uchta sessiya yaratib, ularni turli tartibda o'chiring.

# class Sessiya:
#   def __init__(self, login):
#     self.login = login
#     print(f"Kirish: {self.login}")
#   def __del__(self):
#     print(f"Chiqish: {self.login}")
# s1 = Sessiya("ali")
# s2 = Sessiya("vali")
# s3 = Sessiya("gani")
# del s2
# del s1
# del s3

# # 16 Mashina classi vordamida yaratilgan mashinalar sonini konstruktor va destruktor
# class Mashina:
#   soni = 0

#   def __init__(self, model):
#     self.model = model
#     Mashina.soni += 1

#   def __del__(self):
#     Mashina.soni -= 1
# m1 = Mashina("Cobalt")
# m2 = Mashina("Tracker")
# print("Joriy mashinalar soni:", Mashina.soni)  
# del m1
# print("O'chirilgandan keyin:", Mashina.soni) 

# #17 Kutubxona a'zoligi classini yarating: konstruktor a'zo ragamini avtomatik
# #ravishda (1, 2, 3, ...) bersin.
# class KutubxonaAzoligi:
#   _oxirgi_raqam = 0

#   def __init__(self, ism):
#     KutubxonaAzoligi._oxirgi_raqam += 1
#     self.raqam = KutubxonaAzoligi._oxirgi_raqam
#     self.ism = ism

# a1 = KutubxonaAzoligi("Ali")
# a2 = KutubxonaAzoligi("Vali")
# a3 = KutubxonaAzoligi("Madina")
# print(a1.raqam, a1.ism)  
# print(a2.raqam, a2.ism)  
# print(a3.raqam, a3.ism)  


# #18 Buyurtma classini yarating: konstruktor buyurtma vagini (soat va minut
# #parametr sifatida) va holat = "yangi" ni bersin; destruktor "Buyurtma No...
# #arxivlandi" deb chigarsin
# class Buyurtma:
#   _navbat_raqami = 0
#   def __init__(self, soat, minut):
#     Buyurtma._navbat_raqami += 1
#     self.raqam = Buyurtma._navbat_raqami
#     self.vaqt = f"{soat:02d}:{minut:02d}"
#     self.holat = "yangi"
#   def __del__(self):
#     print(f"Buyurtma N{self.raqam} arxivlandi")

# b1 = Buyurtma(14, 5)
# print(f"N {b1.raqam} | Vaqt: {b1.vaqt} | Holat: {b1.holat}")
# del b1

# #19 Matritsa classi konstruktori gatorlar va ustunlar sonini qabul gilib, nollardan
# #iborat matritsa atributini yaratsin.
# class Matritsa:
#   def __init__(self, qatorlar, ustunlar):
#     self.qatorlar = qatorlar
#     self.ustunlar = ustunlar
#     self.matritsa = [[0 for _ in range(ustunlar)] for _ in range(qatorlar)]

# m = Matritsa(3, 4)
# for qator in m.matritsa:
#   print(qator)

# # 20 Oyinchi classi konstruktori ism va standart giymatli hayot=100, ochko=0
# #parametrlarini olsin. Turli usullarda (pozitsion va kalit so'z bilan) 3 ta obyekt
# class Oyinchi:

#   def __init__(self, ism, hayot=100, ochko=0):
#     self.ism = ism
#     self.hayot = hayot
#     self.ochko = ochko

# p1 = Oyinchi("Aziz", 80, 150)

# p2 = Oyinchi("Jasur")

# p3 = Oyinchi(ism="Dilnoza", ochko=300, hayot=90)

# for p in (p1, p2, p3):
#   print(p.ism, p.hayot, p.ochko)


# #21 Fay! classi konstruktorida "ochildi", alohida yop0 metodida "vopildi" deb
# class Fayl:

#   def __init__(self, nomi):
#     self.nomi = nomi
#     self.ochiq = True
#     print(f"{self.nomi}: ochildi")

#   def yop(self):
#     if self.ochiq:
#       self.ochiq = False
#       print(f"{self.nomi}: yopildi")

#   def __del__(self):
#     if self.ochiq:
#       self.yop()
# f1 = Fayl("hisobot.txt")
# f1.yop() 
# f2 = Fayl("log.txt")
# del f2 