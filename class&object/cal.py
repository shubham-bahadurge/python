class shubham:
    name = "abhiman"
    @classmethod
    def shubhi(cls):
        print(f"{cls.name}")
    @property
    def name(cls):
            return(f"{cls.fname}")
    @name.setter
    def name(cls,value):
         cls.fname = value
         

a = shubham()
a.name = "aarti"
a.shubhi()
print(f"{a.fname}shubhii")
class aarti(shubham):
    name="shubham"


s = aarti()
print(s.name)

class shubham :
    def __init__(self , n):
        self.n= n
    def __add__(self , num):
       return self.n + num.n
a = shubham(1)
b = shubham(2)
print(a+b)
class shubhiiii :
    n = 2
    @property
    def add(self):
        return self.n*self.n
a = shubhiiii()
print(a.add)