temp = int(input())
if temp > 35:
    print("CANCEL SCHOOL")
else: print("NORMAL CLASSES" if temp <= 30 else "CANCEL TWO CLASSES")