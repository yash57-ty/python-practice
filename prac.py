t=(1,2,3,1)
print(t.count(1))
l=[1,23,45,6,7,78]
print(l[::-2])
s={1,2,3}
print(s.remove(2))
for idx,x in enumerate(l,0):
    print(idx,x)
l=["yash","jash","shreya"]
print(list(map(lambda x:x.upper(),l)))
# class student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def __init__(self,std):
#         self.std=std
# s=student("ysdh",55)

# from abc import ABC,abstractmethod

# class payme(ABC):
#     @abstractmethod
#     def so():
#         print("prac")

# class UPI(payme):
#     def so():
#         pass
def func():
    for x in l:
        yield x

t=func()
print(next(t))    
print(next(t))