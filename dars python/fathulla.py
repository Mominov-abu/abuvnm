#1
class Telefon:
    def __init__(self, pin):
        self.__pin = pin
        self.ochiq = False

    def qulfni_och(self, pin):
        if pin == self.__pin:
            self.ochiq = True
            print("Telefon ochildi")
        else:
            print("PIN kod noto'g'ri")


telefon = Telefon(1234)

telefon.qulfni_och(1111)
telefon.qulfni_och(1234)

#2
class Mahsulot:
    def __init__(self, narx):
        self.__narx = narx

    def narx_ber(self, narx):
        if narx >= 0:
            self.__narx = narx
        else:
            print("Narx manfiy bo'lmaydi")

    def narxni_kor(self):
        print(self.__narx)
    m = Mahsulot(50000)
    m.narx_ber(-10000)
    m.narxni_kor()

class Mahsulot:
    def __init__(self, narx):
        self.__narx = narx

    def narx_ber(self, narx):
        if narx >= 0:
            self.__narx = narx
        else:
            print("Narx manfiy bo'lmaydi")

    def narxni_kor(self):
        print(self.__narx)


m = Mahsulot(50000)
m.narx_ber(-10000)
m.narxni_kor()

#3
class Ombor:
    def __init__(self, son):
        self.__son = son

    def qabul(self, n):
        if n > 0:
            self.__son += n
            print("Mahsulot qabul qilindi")
        else:
            print("Noto'g'ri son")

    def berish(self, n):
        if n > 0 and n <= self.__son:
            self.__son -= n
            print("Mahsulot berildi")
        else:
            print("Mahsulot yetarli emas")

    def korsat(self):
        print("Ombordagi mahsulot:", self.__son)


o = Ombor(50)
o.qabul(20)
o.berish(10)
o.korsat()

#4
class Lift:
    def __init__(self):
        self.__qavat = 1

    def yuqoriga(self):
        if self.__qavat < 9:
            self.__qavat += 1
            print("Qavat:", self.__qavat)
        else:
            print("Eng yuqori qavat")

    def pastga(self):
        if self.__qavat > 1:
            self.__qavat -= 1
            print("Qavat:", self.__qavat)
        else:
            print("Eng pastki qavat")


l = Lift()
l.yuqoriga()
l.yuqoriga()
l.pastga()



# 12
class Jurnal:
 def __init__(self):
  self.__baholar = [5, 4, 3, 5]
def baholar(self):
    return self.__baholar.copy()
j = Jurnal()
royxat = j.baholar()
print("Asl baholar:", royxat)
royxat.append(2)
royxat.remove(4)
print("O'zgartirilgan:", royxat)
print("Haqiqiy baholar:", j.baholar())





# 13
class Kutubxona:
 def __init__(self):
  self.__kitoblar = []
def qosh(self, kitob):
    self.__kitoblar.append(kitob)
    print("Kitob qo'shildi")
def ochir(self, kitob):
    if kitob in self.__kitoblar:
        self.__kitoblar.remove(kitob)
        print("Kitob o'chirildi")
    else:
        print("Kitob topilmadi")
def soni(self):
    print("Kitoblar soni:", len(self.__kitoblar))
k = Kutubxona()
k.qosh("Python")
k.qosh("Java")
k.qosh("HTML")
k.soni()
k.ochir("Java")
k.soni()








# 11
class Pasport:
 def __init__(self, seriya, raqam, manzil):
  self.__seriya = seriya
  self.__raqam = raqam
  self.__manzil = manzil
def malumot(self):
    print("Seriya:", self.__seriya)
    print("Raqam:", self.__raqam)
    print("Manzil:", self.__manzil)
def manzil_ozgartir(self, yangi):
    self.__manzil = yangi
p = Pasport("AA", "1234567", "Toshkent")
p.malumot()
p.manzil_ozgartir("Samarqand")
p.malumot()