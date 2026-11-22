am = int(input())
mylist = list(map(int, input().split()))
yes = False
for n in range(1, am):
    if mylist[n] > 0 and mylist[n-1] > 0:
        yes = True
        break
    if mylist[n] < 0 and mylist[n-1] < 0:
        yes = True
        break
print("NO") if yes == False else print("YES")