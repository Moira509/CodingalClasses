print("---WElCOME TO MY CALCULATOR PROGRAME---")
print("Select operation")
print("1. Add")
print("2. Substract")
print("3. Multiply")
print("4. Divide")

choice = int(input("Enter choice (1/2/3/4): "))

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

def add(x, y):
    print("The sum is :",x+ y)

def sub(x, y):
    print("The sub is :",x- y)

def mul(x, y):
    print("The mul is :",x* y)

def div(x, y):
    print("The div is :",x// y)       


if choice == 1:
    add(num1,num2)

elif choice == 2:
    sub(num1,num2)

elif choice == 3:
    mul(num1,num2)

elif choice == 4:
    div(num1,num2)

else:
    print("Invalid choice.")  