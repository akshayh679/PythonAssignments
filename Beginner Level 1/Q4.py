start = int(input("Start: "))
stop = int(input("Stop: "))

odd_sum = 0
for i in range(start, stop + 1):
    if i % 2 != 0:
        odd_sum += i

print("Sum of odd numbers:", odd_sum)
