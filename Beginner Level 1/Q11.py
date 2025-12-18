num = int(input("Enter number: "))

while num >= 10:
    sum_digits = 0
    for digit in str(num):
        sum_digits += int(digit)
    num = sum_digits

print("Final Output:", num)
