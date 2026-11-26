class Student:
    def set_name(self,num):
        self.num=num
    def get_name(self):
        return self.num
student1 =Student()
student1.set_name("Reetesh")
print(student1.get_name())