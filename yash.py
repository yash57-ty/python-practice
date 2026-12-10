import os

# if(not os.path.exists("data")):
#     os.mkdir("data")

# # for i in range(0,100):
# #     os.mkdir(f"data/day{i+1}")

# print(os.listdir("data"))

# os.system('date')

with open('mytxt.txt', 'w') as f:
    f.write("hello world")
    f.truncate(3)

with open('mytxt.txt','r') as f:
    print(f.read())
    print(f.tell())
    f.seek(0)
    print(f.tell())
    f.close()