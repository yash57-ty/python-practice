#time module
# import time

# t=time.localtime()
# print(time.strftime("%S",t))

# #warlus operator

# a=True
# print(a:=False)
# print(a)


# #ASync Io

# import time

# async def function1():
#     print("func1")
    
# async def function2():
#     print("func2")
    
# async def function3():
#     time.slepp(5)
#     print("func")
    
# async def main():
#     await function1()
#     await function2()
#     await function3()


# import requests as req 

# res = req.get("https://jsonplaceholder.typicode.com/todos/2")
# print(res.defjson())

# def my_generator():
#     yield 1
#     yield 2
#     yield 3

# gen = my_generator()
# print(next(gen))

# multithreading

import threading
import time

def func(second):
    print(f"sleeping for{second}")
    time.sleep(second)

#func(4)
# func(2)
# func(1)

t1=threading.Thread(target=func,args=[4])
t2=threading.Thread(target=func,args=[2])
t3=threading.Thread(target=func,args=[1])

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()
# all execute in 4 seconds


