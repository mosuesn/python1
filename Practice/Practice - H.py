cake1, cake2 = int(input()), int(input())
bag1, bag2 = int(input()), int(input())

if max(cake1, cake2) <= max(bag1, bag2) and min(cake1, cake2) <= min(bag1, bag2):
    print("YES")
else: print("NO")