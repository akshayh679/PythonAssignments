num1 = int(input("Enter number1: "))
num2 = int(input("Enter number2: "))

max_num = max(num1, num2)

while True:
    if max_num % num1 == 0 and max_num % num2 == 0:
        print("LCM:", max_num)
        break
    max_num += 1
