#1. Parol tekshiruvchi
#Parol classini yarating. U parol matnini saqlasin va quyidagi metodlarga ega bo'lsin:
#- uzunlik_yetarli() — parolda kamida 8 belgi bormi;
#- katta_harf_bor() — kamida bitta katta harf bormi;
#- raqam_bor() — kamida bitta raqam bormi;
#- daraja() — yuqoridagi uchta metodni chaqirib, "zaif", "o'rta" yoki "kuchli" deb qaytarsin.
#Misol: "qwerty" → zaif, "Idu2026!" → kuchli.

class Parol:
    def __init__(self, login, matn):
        self.login = login
        self.matn = matn
    def uzunlik_yetarli(self):
        return len(self.matn) >= 8
    def katta_harf_bor(self):
        return any(h.isupper() for h in self.matn)
    def raqam_bor(self):
        return any(h.isdigit() for h in self.matn)
    def daraja(self):
        ball = sum([
            self.uzunlik_yetarli(),
            self.katta_harf_bor(),
            self.raqam_bor(),
        ])
        if ball == 3:
            return "Parol kuchli malades"
        elif ball == 2:
            return "Paro'l o'rtacha chidasa bo'ladi"
        return "Bu parol juda zaif"
if __name__ == "__main__":
    login = input("Loginni kiriting: ")
    parol = input("Parolni kiriting: ")
    p = Parol(login, parol)
    print(login + ", natija:", p.daraja())  
