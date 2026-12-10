# print("A") if 2>3 else print("NO") if 2==3 else print("B")

# print("YES") if 4>7 else 0
# #that is like ternary operator

# def func():
#     if 1==2:
#         return 1
#     else:
#         return 2
    
# print(func())

# marks=[12,56,15,98,12]
# for index,mark in enumerate(marks,start=1):
#     print(mark)
#     if index==3:
#         print("Harry")

# marks=[[1,2,3,4,5,6],[1,2,2,4],[4,5,7,8,9]]
# for i,mark in enumerate(marks):
#     print(mark) 


#local and global variable as it is other language

# x=4

# def func():
#     global x
#     x=5
#     print(f"hello  {x}")

# func()
# print(f"{x}")

# but this is not appropriate for good programming
# so we will buit our logic that way we won't need it

# f=open('myfile.txt','r')

# text=f.read()
# print(text)

# with open('myfile.txt','a+') as f:
#     f.write("yash")
#     f.seek(0)
#     print(f.read())

# while True:
#     line=f.readline()
#     m1=f.split(",")[0]
#     print(line)
#     if not line:
#         break

# f.seek(10)
# print(f.read())
# print(f.tell())

# #lambda
# l=[1,2,3,4,5,6]
# from functools import reduce as red
# l=list(map(lambda x:x*x,l))

# def helper(l):
#     return l[0]>2

# l1=list(filter(lambda x:x>2,l))
# print(l1)

# l2=red(lambda x,y:x+y,l1)
# print(l2)

# a=[12,3,4,5,5]
# b=[1,2]
# print(a[2] is b[2])
# #is compare identity same as equal to operator



# def greet(fx):
#     def mfx(*args,**kwargs):
#         print("good")
#         fx(*args,**kwargs)
#         print("thanks")
#     return mfx



# @greet
# def func1(a,b):
#     print("hello")
#     print(a,b)

# greet(func1)(1,2)


# try:
#     l=list()
#     l[0]=1
# except Exception as e:
#     print(e)
# except ZeroDivisionError as z:
#     print("hello world"+z)

# from functools import reduce
# l=[1,2,3,45,5,5,72]
# print(list(filter(lambda x:x%2==0,l)))
# print(list(map(lambda x:x*2,l)))
# print(reduce(lambda x,y:x+y,l))
# l1=["yash","jash","romil"]
# res=list(map(lambda x:x.upper(),l1))
# print(5//2)


# dic={
#     "yash":1,
#     "jash":2
# }

# for (key,value) in dic.items():
#     print(dic[key],value,key)

# num=[1,2,2,4]
# print(reduce(lambda x,y:x*y,num))

# def func(a,b):
#     return a+b

# print(func(1,2))


x=complex(2,3)
print(x.real,x.imag)
name="yash"
print(type(x))
print(type(name))
num=[1,2,3,4,5,6]
print(num)
t=(1,32,3,5,5,5)
print(type(t))
st={1,2,2,4,4}
print(type(st))

student= {
    "name":"yash",
    "rollno":21
}

print(student["name"])

l=[1,2,3,4,5,6]
l.append(10)
print(l)
s="yash"
x=s.replace("y","ooo")
print(x.count("o"),x.title())
print(s[::-1],x.capitalize(),x.upper())
x="abc yash ??????abccab?"
print(x.find(" "))
print(x.strip("abc"))


def helper(max_val):
    c = max_val
    while c <= 10:
        yield c  
        c += 2

s="abc"+"xyz"
print(s)
count = helper(2)
print("First call:", next(count),next(count),next(count))

def helper():
    for i in range(10):
        yield i

l=[[1,2,3],[4,5,6],[7,8,9]]
for i in range(len(l)):
    for j in range(len(l[i])):
        print(l[i][j])

x=helper()
print(next(x))
print(next(x))
print(next(x))
print(next(x))

l=[[i]*8 for i in range(1,10,2)]
print(l)

t="Python Programming"
print("Python P" in t)

a=10
s="hello world"
print("hello \"world\"")
s="10"*2
print(s[:])
s="banana"
print(s.rfind('a'))
print("***python***".strip("*"))
l=[1,23,54,5]
l=l[::-1]
print(l)

a=10
b=a
b=5
print(b,a)
print(l.reverse())

class c1:
    cname="yash"
    def __init__(self,name):
        self.name=name
    
    @classmethod
    def display(cls,data):
        cls.cname=data
    
    @staticmethod
    def add(a,b):
        return a+b


c=c1("yash")
print(c.cname)
c.display("jash")
print(c.cname)
c1.cname="jenil"
print(c.cname)
print(c1.add(4,5))

print(c1.add(1000,2000))

