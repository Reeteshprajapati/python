# class Car:
#     def __init__(self,orgname):     # Constructor
#         # pass//without write run 
#         self.name = orgname;
#         print("adding new student inthe database...")
# c1 = Car("Reetesh_Prajapati");
# print(c1.name)
# c2 = Car("Neetesh_Prajapati");
# print(c2.name)

# ---------------------------------
# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks

#     def get_avg(self):
#         sum = 0
#         for val in self.marks:
#             sum+=val
#         print("hii, ",self.name," ","avarage is ", sum/4)

# s1 = Student("Reetesh_Prajapati" , [99,98,100,97])
# s1.get_avg()

# ----------Static Method #Decorator-----------------------
class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    @staticmethod
    def hello(): #perameter me self nahi write karn eke liye 
        print("hiii")

    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum+=val
        print("hii, ",self.name," ","avarage is ", sum/4)

s1 = Student("Reetesh_Prajapati" , [99,98,100,97])
s1.get_avg()
