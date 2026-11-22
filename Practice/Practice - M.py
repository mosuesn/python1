var = input()
mylist = list(map(int, input().split()))
adder = int(input())
for n in range(len(mylist)):
    mylist[n]+=adder
    mylist[n]=str(mylist[n])
print(" ".join(mylist))