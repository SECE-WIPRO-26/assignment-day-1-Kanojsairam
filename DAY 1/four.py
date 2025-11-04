a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

sum = a + b

if sum % 2 == 0:
    print(f"The sum {sum} is EVEN.")
else:
    print(f"The sum {sum} is ODD.")