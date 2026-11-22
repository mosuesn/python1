var = input()
mylist = list(map(int, input().split()))
print(" ".join(map(str, mylist[::2])))