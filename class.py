# class Car:
#     def __init__(self,brand,color):
#         self.brand=brand
#         self.color=color

# car1 = Car("toyota","black")
# print(car1.brand)
# print(car1.color)

# class Demo:
#     def myname(self,name):
#         print("my name is ",name)

# object1=Demo()
# object1.myname("hello")

class circle:
    def __init__(self,r):
        self.r=r;

    def findArea(self):
        return 3.14*self.r*self.r
    
r=int(input("Enter the radius"))
c=circle(r)

area=c.findArea()
print("Area = ",area)

