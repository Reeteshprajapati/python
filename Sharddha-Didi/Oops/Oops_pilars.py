#Abstraction
class Car:
    def __init__(self):
        self.brk = False;
        self.acc = False;
        self.clutch = False;
    def start(self):
        self.acc = True;
        self.clutch = True;
        print("Car Starting....")
c1 =Car();
c1.start();
#del delete the object property 
del c1 
