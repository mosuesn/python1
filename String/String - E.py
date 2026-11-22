wins = input()
A, B = wins.count("A"), wins.count("B")

if A > B: print("ALICE")
elif B > A: print("BOB")
else: print("DRAW")