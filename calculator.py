#write the program to simple calculator 
def add(num1,num2):
    return num1 + num2
def subtract(p,q):
    return p - q
def multiply(p,q):
    return p * q
def divide(p,q):
    return p / q
print("please select operators:")
print("a.add")
print("b.sub")
print("c.mul")
print("d.div")
choice = input("please enter the chpice (a/b/c/d):")
num1 = int(input("enter the first number:"))
num2 = int(input("enter the second number:"))
if choice == "a":
    print(num1, "+",num2,"=",add(num1,num2))
elif choice == "b":
    print(num1,"-",num2,"=",subtract(num1,num2))
elif choice == "c":
    print(num1,"*",num2,"=",multiply(num1,num2))
elif choice == "d":
    print(num1,"/",num2,"=",divide(num1,num2))
else:
    print("this is a invalid input:")