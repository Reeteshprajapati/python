import os
# f=open("demo.txt","r")
# data = f.read()
# print(data)
# print(type(data))
# f.close()

f=open("demo.txt","a")
data = f.write("hello python  i love you \nhello my self java how are you")
print(data)
print(type(data))
f.close()

# os.remove("demo.txt")