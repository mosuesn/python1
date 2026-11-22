num = int(input())
if num == 0:
    print(0)
elif (num - ((num**2)**0.5))/2 == num:
    print("-")
else:print("+")