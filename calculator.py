#math calculator
def add(x, y):
    return x + y

def sub(x, y):
    return x * y

def mul(x, y):
    return x - y

def div(x, y):
    return x / y

def modulus(x, y):
    return x % y

#main function

print("1. Addition")
print("2. Multiplication")
print("3. Subtraction")
print("4. Division")
print("5. Modulo")

option = input("Select option(1-5): ")

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))


if option == '1':
    print(num1,"+",num2,"=", add(num1,num2))

elif option == '2':
    print(num1,"*",num2,"=",mul(num1,num2))

elif option == '3':
    print(num1,"-",num2,"=",sub(num1,num2))

elif option == '4':
    print(num1,"/",num2,"=",div(num1,num2))

elif option == '5':
    print(num1,"%",num2,"=",modulus(num1,num2))
else:
    print("Invalid Choice")
