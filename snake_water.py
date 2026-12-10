

# team="mi"
# q=["csk","mi","mi"]

# if team== q[1] or team in q:
#     print("yes")
# else:
#     print("NO") 

# import random

# choices=["snake","water","gun"]

# computer=random.choice(choices)

# user=input("enter snake,water,gun").lower()

# print("computer chosse:",computer)

# if()

class library:
    def __init__(self):
        self.nobook=0
        self.books=[]

    # def addBook(self,book):
    #     self.books.append(book)
    #     self.nobook=self.nobook+1
    
    def showInfo(self):
        for book in self.books:
            print(book)

    @property
    def getbook(self):
        return self.nobook
    
    @getbook.setter
    def getbook(self,newbook):
        self.books.append(newbook)
        self.nobook+=1

l1=library()
l1.getbook="yash"
print(l1.getbook)
l1.showInfo()

