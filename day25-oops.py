'''
class Flipkart:
    products = {'laptop':98765,
                'phone':89765,
                'earphones':854,
                'bags':123}


    @classmethod
    def showProducts(cls):
        print(cls.products)

    def register(self,name,phno):
        self.username = name
        self.phonenumber = phno
        print(f'Welcome to flipkart {self.username},shop now!!!')

    @staticmethod
    def discount():
        print("Hey all, 10% discountis going on, show now!!!!!!!!!!!!!!!")


charan = Flipkart()
charan.register('charan','9876543210')
charan.discount()
charan.showProducts()


class Flipkart:
    def __init__(self,name,phno):
        self.username=name
        self.phonenumber=phno
        print(f'Welcome to flipkart {self.username} ,shop now!!!')
charan=Flipkart('charan','5874965369')


'''































