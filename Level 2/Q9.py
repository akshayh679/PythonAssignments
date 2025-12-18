l=[10,20,30]
try: print(l[int(input())])
except IndexError: print("Index out of range")