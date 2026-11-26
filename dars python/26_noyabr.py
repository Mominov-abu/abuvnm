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