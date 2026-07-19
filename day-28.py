'''
#method overriding

class Hotstar:
    def __init__(self,name):
        self.name = name
        print(f'Hello {self.name}, Welcome to the hotstar')

    def login(self):
        print("You can login")
    def search(self):
        print("You can search")
    def categories(self):
        print("You can see the divisions")
    def playcontrollers(self):
        print("You can pause,resume and paly")
    def livesports(self):
        print("You can watch the sports on live")

    def ads(self):
        print("Ads will run")
    def movies(self):
        print("Limited movies")
    def downloads(self):
        print("Can't download")
    def quality(self):
        print("Clarity will be limited")


class PremiumUser(Hotstar):
    def __init__(self,name):
        self.name = name
        print(f'Hello {self.name}, Welcome to the hotstar premium--------')
        
    def ads(self):
        print("Ads will not run")
    def movies(self):
        print("Unlimited movies")
    def downloads(self):
        print("Can download and watch offline")
    def quality(self):
        print("Clarity will be high")


amulya = Hotstar('amulya')
amulya.login()
amulya.search()
amulya.categories()
amulya.playcontrollers()
amulya.livesports()
amulya.ads()
amulya.movies()
amulya.downloads()
amulya.quality()

Ammu = PremiumUser('Ammu')
Ammu.login()
Ammu.search()
Ammu.categories()
Ammu.playcontrollers()
Ammu.livesports()
Ammu.ads()
Ammu.movies()
Ammu.downloads()
Ammu.quality()


#operator overloading

class Number:
    
    def __init__(self,num):
        self.num = num

    def __add__(self,other):
        return self.num + other.num
    def __sub__(self,other):
        return self.num - other.num
    def __mul__(self,other):
        return self.num * other.num
    def __eq__(self,other):
        return self.num == other.num
    def __lt__(self,other):
        return self.num < other.num
    def __gt__(self,other):
        return self.num > other.num

a = Number(10)
b = Number(20)

print(a+b)
print(a-b)
print(a*b)
print(a==b)
print(a<b)
print(a>b)
'''

#Abstraction-hiding complexity from user

from abc import ABC,abstractmethod

class PhonePay(ABC):
    
    def input(self):
        print("You can scan to enter the number")
    def amount(self):
        print("You can enter amount to pay")
    def pin(self):
        print("You can enter the pin")

    @abstractmethod
    def verification(self):
        pass
    
    def paymentstatus(self):
        print("Your amount transforred successfully/failed")

class HDFC(PhonePay):
    def verification(self):
        print("Verification is completed through the hdfc")

class SBI(PhonePay):
    def verification(self):
        print("Verification is completed through the sbi")

class UNION(PhonePay):
    def verification(self):
        print("Verification is completed through the union")

class AXIS(PhonePay):
    def verification(self):
        print("Verification is completed through the axis")

amulya = HDFC()
amulya.input()
amulya.amount()
amulya.pin()
amulya.verification()
amulya.paymentstatus()

pranaya = SBI()
pranaya.input()
pranaya.amount()
pranaya.pin()
pranaya.verification()
pranaya.paymentstatus()

sravani = UNION()
sravani.input()
sravani.amount()
sravani.pin()
sravani.verification()
sravani.paymentstatus()

akanksha = AXIS()
akanksha.input()
akanksha.amount()
akanksha.pin()
akanksha.verification()
akanksha.paymentstatus()
