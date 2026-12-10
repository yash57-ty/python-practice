# class person:
#     x="yash"

#     def __init__(self,name):
#         self.name=name

#     def func(self):
#         print(self.name)

# p1=person("hi")
# p2=person("hello")
# p1.x="jsh"
# p1.func()
# print(p1.x)
# p2.func()
# print(p2.x)
 

# class Myclass:
#     def __init__(self,val):
#         self._value=val

#     def show(self):
#         print(f"{self._value}")

#     @property
#     def value(self):
#         print("hello")
#         return 10*self._value

#     @value.setter 
#     def value(self,new_value):
#         print("hi")
#         self._value=new_value/10


# obj=Myclass(10)
# obj.value=25
# print(obj.value)  
# obj.show()


# class Employee:
#     def __init__(self,name,id):
#         self.name=name
#         self.id=id

#     def showdetail(self):
#         print(f"{self.id}  {self.name}")
    

# class Programmer(Employee):
#     def __init__(self,name,id):
#         super().__init__(name,id)
#         self.__name="yash"

#     def showlang(self):
#         print(f"default language")

# e1 = Employee("Rohan Das", 400)
# e1.showdetail()
# e2 = Programmer("Harry", 4100)
# e2.showdetail()
# e2.showlang()


# class student:
#     def __init__(self):
#         self.__name="yash"

#     def showlang(self):
#         print(f"default language{self.__name}{self.name}{self.rollno}")

# s1=student()
# print(s1._student__name)
# #that is private aceess but pyhon indirectly accesee private attribte also
# print(s1.__dir__())


# s=student()
# s.name="yash"
# print(s.name)
# s1=student()
# s1.name="jash"
# s1.rollno=10
# print(s1.rollno)
# s1.showlang()
# s.showlang()

# s=[Employee("yash",10)]*10
# s1=Employee("yash",11)
# s1.showdetail()
# p1=programmer("yash",10)
# p1.showdetail()

# class math:
#     c=0
#     def __init__(self,num):
#         self.num=num

#     @staticmethod
#     def add(self):
#         print(f"{self.num}")

    

# m1=math(5)
# math.add(m1)
# m2=math(2)
# math.add(m2)
# m3=math(4)
# math.add(m3)

# instance vs class variable

# class Employee:
#     companyname="Apple"
#     def __init__(self,name):
#         self.name=name

#     def show(self):
#         print(f"{self.name}+{self.companyname}")

# e1=Employee("yash")
# e1.show()
# ''' if we remove  argument self from 
# show method so give error of this statement'''
# '''python automatically convert this to next statement'''
# Employee.show(e1)
# e2=Employee("jash")
# # e2.name="yash"
# e3=Employee("jenil")

# class Employee:
#     company="apple"
#     def show(self):
#         print(f"{self.name}+{self.company}")

#     @classmethod
#     def change(cls,newcompany):
#         cls.company=newcompany

# e1=Employee()
# e1.name="yash"
# e1.show()
# e1.change("Tesla")
# e1.show()
# print(Employee.company)

# class Employee:

#     def __init__(self,name,salary):
#         self.name=name
#         self.salary=salary

#     @classmethod
#     def fromstr(self,string):
#         return self(string.split("-")[0],int(string.split("-")[1]))
    

# e=Employee("yash",12000)
# print(e.name)
# print(e.salary)

# string="yash-13000"
# # e=Employee(string.split("-")[0],string.split("-")[1])
# e1=Employee.fromstr(string)
# print(e1.__dict__)
# print(e1.name)
# print(e1.salary)

# x=(1,2,3)
# print(dir(x))
# print(x.__add__((1,23,1)))

# super-=-keyword

# class parent:
#     def __init__(self,name,id):
#         self.name=name
#         self.id=id

#     def parent_method(self):
#         print("help")

# class child(parent):
#     def __init__(self,name,id,lang):
#         self.lang=lang
#         super().__init__(name,id)
#     def parent_method(self):
#         super().parent_method()
#         print("hi")
#     def child_method(self):
#         print("this is the child")

# c1=child("yash","2324",1)
# c1.parent_method() 


# class Shape:
#     def __init__(self,x,y):
#         self.x=x
#         self.y=y

#     def area(self):
#         return self.x*self.y
    
# class Circle (Shape):
#     def __init__(self,radius):
#         self.radius=radius
#         super().__init__(radius,radius)
#     def area(self):
#         return 3.14*super().area()
    
# c=Circle(3)
# print(c.area())


#magic/Dunder methods

# class Employee:
#     name="yash"

#     def __len__(self):
#         i=0
#         for c in self.name:
#             i=i+1
#         return i
#     def __str__(self):
#         return f"{self.name}"

# if __name__=="__main__":
#     e=Employee()
#     print(e.name)
#     print(len(e))

# method overriding as it is c++

# class Vector:
#     def __init__(self,i,j):
#         self.i=i
#         self.j=j

#     def __str__(self):
#         return f"{self.i}+{self.j}"
    
#     def __add__(self,x):
#         return Vector(self.i+x.i,self.j+x.j)

#     def __mul__(self,x):
#         return Vector(self.i*x.i,self.j*x.j)
    

# v1=Vector(1,2)
# print(v1)

# v2=Vector(2,4)
# print(v2)

# print(v1+v2)

# v3=Vector(1,4)
# print(v3)

# print(v2*v3)

#single inheritance same as c++ or java
#multiple inheritance
#hybrid inheritance

#in multiple inheritance ambiguity not ocuur like c++
#class Person(Employee,dancer)
# so employee method will call only 

# import time
# # init=time.time()
# # for i in range(500000):
# #     print(i)
# # print(time.time()-init)

# print(time.strftime("%H %M"))

# foods = list()
# while (food := input("What food do you like?: ")) != "quit":
#     foods.append(food)

# print(foods)

# import shutil

# shutil.copy("last.py","harry.py")