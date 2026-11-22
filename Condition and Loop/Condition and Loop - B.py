scores = int(input())
if scores <= 40:
    print("Emerging")
else: print("Developing" if scores <= 80 else "Achieved")