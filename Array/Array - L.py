var = int(input())
mylist = list(map(int, input().split()))
for n in range(var):
    mylist[n] = abs(mylist[n])
print(" ".join(map(str, mylist)))