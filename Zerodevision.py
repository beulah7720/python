'''print("Hello")
try:
    print(10/0)
except ZeroDivisionError:
        print(10/2)
print("Hi")'''
'''try:
    x=int(input("Enter First Number: "))
    y=int(input("Enter Second Number: "))
    print(x/y)
except ZeroDivisionError:
    print("A")
except valueError:
    print("B")'''
'''try:
    print("try")
except:
     print("except")
finally:
     print("finally")'''
'''class Car:

    def start(self):
        if not self.running:
            self.running = True
        print(self.year,self.make, self.model,"stopped.")

car1 = car("Toyota","Corolla",2022)
car2 = car("honda", "Civic", 2021)

car1.start()
car1.stop()

car2.start()
car2.stop()'''
    
'''class animal:
    def eat(self):
        print("animal eats food")
class cat(animal):
    def soun1(self):
        print(" cat say meow")
class dog(animal):
    def soun2(self):
        print("dog says bow")
class bird(animal):
    def soun3(self):
        print(" bird says chick")
d=dog()
c=cat()
e=bird()
print("dog")
d.eat()
d.soun2()
print("cat")
c.eat()
c.soun1()
print("bird")
e.eat()
e.soun3()'''

try:
    x=int(input("Enter First Number:"))
    y=int(input("Enter Second Number:"))
    print("Result:",x/y)
except ZeroDivisionError:
        print("ZeroDivisionError:Can't divide with zero")
   
