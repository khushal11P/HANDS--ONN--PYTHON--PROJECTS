operation = input("Enter Your Choice = ")
x = int(input("Enter Your First Number = "))
y = int(input("Enter Your Second Number = "))
if operation == "+":
    print(f"Your Result is = {x+y}")
elif operation == "-":
    print(f"Your Result is = {x-y}")
elif operation == "*":
    print(f"Your Result is = {x*y}")
elif operation == "/":
    print(f"Your Result is = {x/y}")
else:
    print("Operation not choosen")
