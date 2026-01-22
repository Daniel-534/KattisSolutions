n = int(input())

CountS = 0
CountM = 0
CountL = 0

NumberOfBoxes = 0
for _ in range(n):
    s, l = map(str, input().split())
    l = int(l)
     
    if s == "S":
        CountS += l
    elif s == "M":
        CountM += l
    else:
        CountL += l

if CountS%6 != 0:
    NumberOfBoxes += CountS//6 + 1
else:
    NumberOfBoxes += CountS//6

if CountM%8 != 0:
    NumberOfBoxes += CountM//8 + 1
else:
    NumberOfBoxes += CountM//8

if CountL%12 != 0:
    NumberOfBoxes += CountL//12 + 1
else:
    NumberOfBoxes += CountL//12

print(NumberOfBoxes)
