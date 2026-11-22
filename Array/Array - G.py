am = int(input())
mylist = list(map(int, input().split()))
distinct =  []
for n in mylist:
    if n not in distinct:
        distinct.append(n)
print(len(distinct))