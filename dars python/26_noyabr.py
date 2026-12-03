#1. Parol tekshiruvchi
#Parol classini yarating. U parol matnini saqlasin va quyidagi metodlarga ega bo'lsin:
#- uzunlik_yetarli() — parolda kamida 8 belgi bormi;
#- katta_harf_bor() — kamida bitta katta harf bormi;
#- raqam_bor() — kamida bitta raqam bormi;
#- daraja() — yuqoridagi uchta metodni chaqirib, "zaif", "o'rta" yoki "kuchli" deb qaytarsin.
#Misol: "qwerty" → zaif, "Idu2026!" → kuchli.

# class Parol:
#     def __init__(self, login, matn):
#         self.login = login
#         self.matn = matn
#     def uzunlik_yetarli(self):
#         return len(self.matn) >= 8
#     def katta_harf_bor(self):
#         return any(h.isupper() for h in self.matn)
#     def raqam_bor(self):
#         return any(h.isdigit() for h in self.matn)
#     def daraja(self):
#         ball = sum([
#             self.uzunlik_yetarli(),
#             self.katta_harf_bor(),
#             self.raqam_bor()
#         ])
#         if ball == 3:
#             return "Parol kuchli malades"
#         elif ball == 2:
#             return "Paro'l o'rtacha chidasa bo'ladi"
#         return "Bu parol juda zaif"
# if __name__ == "__main__":
#     login = input("Loginni kiriting: ")
#     parol = input("Parolni kiriting: ")
#     p = Parol(login, parol)
#     print(login + ", natija:", p.daraja())  




# 2. Kirish urinishlarini cheklash
#Hisob classida login, parol va xato urinishlar soni saqlansin. kirish(parol) metodi 
#to'g'ri parolda "Xush kelibsiz" qaytarsin. Ketma-ket 3 marta xato kiritilsa, hisob bloklansin.
#Bloklangan hisobga keyin to'g'ri parol bilan ham kirib bo'lmasin.


# class Hisob:
#     def __init__(self, login, parol):
#         self.login = login
#         self.parol = parol
#         self.xato_urinishlar = 0
#         self.bloklangan = False
#     def kirish(self, parol):
#         if self.bloklangan:
#             return "Hisob bloklangan"
#         if parol == self.parol:
#             self.xato_urinishlar = 0
#             return "Xush kelibsiz qaqatoyim "
#         self.xato_urinishlar += 1
#         if self.xato_urinishlar >= 3:
#             self.bloklangan = True
#             return "Hisob bloklandi udachi sizga"
#         return "Parol noto'g'ri uko "
# if __name__ == "__main__":
#     login = input("Yangi hisob logini: ")
#     parol = input("Yangi hisob paroli: ")
#     h = Hisob(login, parol)
#     print("Hisob yaratildi. Endi kirib ko'ring.")
#     while True:
#         urinish = input("Parolni kiriting: ")
#         natija = h.kirish(urinish)
#         print(natija)
#         if natija == "Xush kelibsiz" or h.bloklangan:
#             break  



#3. Firewall
#Firewall classi ruxsat berilgan portlar va bloklangan IP manzillar ro'yxatini saqlasin. Metodlari:
#- port_och(port) — portni ruxsat berilganlar ro'yxatiga qo'shadi;
#- ip_blokla(ip) — IP manzilni bloklanganlar ro'yxatiga qo'shadi;
#- tekshir(ip, port) — "RUXSAT", "RAD: IP bloklangan" yoki "RAD: port yopiq" deb javob qaytaradi.
# class Frewall:
#     def __init__(s, portlar, ip_manzillar):
#         s.portlar = portlar
#         s.ip_manzillar = ip_manzillar
#     def port_och(s, port):
#         s.portlar.append(port)
#     def ip_blokla(s, ip):
#         s.ip_manzillar.append(ip)
#     def tekshir(s, ip, port):
#         if ip in s.ip_manzillar:
#             return "RAD: IP bloklangan"
#         if port in s.portlar:
#             return "RUXSAT"
#         return "RAD: port yopiq"
# f = Frewall([], [])
# f.port_och(443)
# f.ip_blokla("10.0.0.5")
# print(f.tekshir("10.0.0.5", 443))
# print(f.tekshir("8.8.8.8", 22))
# print(f.tekshir("8.8.8.8", 443))








 # -------------------------- 1-dekabr Klass xususiyati va obyekt xususiyatlari
# class xususiyatlari va obyekt xususiyatlari






# class Talaba:
#     universitet = "IDU"            # class xususiyati
#     talabalar_soni = 0             # class xususiyati
 
#     def __init__(self, ism):
#         self.ism = ism             # obyekt xususiyati
#         Talaba.talabalar_soni += 1

# t = Talaba("Gulnora")               
# setattr(t, "kurs", 3)
# print(t.__dict__) # lug'at
# print(getattr(t,"kurs"))            # 3
# print(hasattr(t, "telefon"))      # False
# print(getattr(t, "telefon", "yo'q"))   # yo'q
# delattr(t, "kurs") # del t.kurs
# print(vars(t))                    # {'ism': 'Gulnora'}


# #Oxshashlari 

# a = Talaba("Abu")
# print(vars(a))
# print(a.__dict__)
# setattr(a, "yosh",18)
# print(vars(a))
# print(getattr(a, "ism"))
# print(getattr(a,"kurs","O'qimaydi!"))
# print(vars(a))
# print(hasattr(a,"guruh"))
# delattr(a,"yosh")
# print(a.__dict__)





# a = Talaba("Ali")
# b = Talaba("Vali")
# a.universitet = "NUU"
# c = Talaba("Sanjar")
# print(a.universitet, b.universitet, c.universitet) 
# print(Talaba.talabalar_soni)          # 2

# print(a.__dict__,b.__dict__)
# print(Talaba.__dict__)





# class Talaba:
#     def __init__(self, ism , yosh): #konstruktor
#         self.ism = ism 
#         self.yosh = yosh
#         Talaba.sanoq += 1

#     # Obyekt metodi
#     def info(self):
#         print(self.ism, self.yosh)
    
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



# # Obyektda "telefon" xususiyati bo'lmasa, hasattr( bilan tekshirib, uni go'shing.

# class Talaba:
#     def __init__(self, ism, kurs):
#         self.ism = ism
#         self.kurs = kurs
# talaba = Talaba("Zarina", 2)
# if not hasattr(talaba, "telefon"):
#     setattr(talaba, "telefon", "+998901234567")
# print(talaba.telefon) 
# print(vars(talaba))    


# #Obyektning barcha xususiyatlarini vars( yordamida "nom: qiymat" ko'rinishida
# #chigaring.




