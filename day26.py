
class Instagram:
    def __init__(self,username,password,cf):
        self.username = username
        self.__password = password
        self._cf = cf

    def getpassword(self):
        return self.__password

    def setpassword(self,new_password):
            self.__password = new_password

    @property
    def accesscf(self):
        return self._cf
    @accesscf.setter
    def accesscf(self,new_friend):
        self._cf.append(new_friend)

amulya = Instagram('amulya','amulya@14',['pranaya','sreeja','nabiha'])
print("Before Username:",amulya.username)
amulya.username = 'pranaya'
print("After Username:",amulya.username)


print("Before Password:",amulya.getpassword())
amulya.setpassword('pranaya@123')
print("After close friend:",amulya.accesscf)
