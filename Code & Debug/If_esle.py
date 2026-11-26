#IF-ELSE
# user = input()
# if user!=0:
#     print("good")
# if(user!=0):
#     print(f"user input is : {user}")
# else:
#     print("Default")    

# ternary 
# age = int(input("enter your age = "))
# status = "Adult" if 18>=age else "Minor"
# print(f"This is my response : {status}")

# leap year
year = int(input("Enter a year = "))
if (year%4 == 0 and year%100 !=0) or(year%400 ==0):
    print(f"Leap Year : {year}")
else:
    print(f"Not a Leap Year : {year}")