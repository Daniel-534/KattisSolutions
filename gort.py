N = int(input())

s = []
k = 0

for i in range(N+1):
        if i != N:
            a = int(input())
            s.append(a)
        else:
            k = int(input()) 

sTotal = 0

for i in s:
    if i % k == 0:
        sTotal += i
    else:
        continue

print(sTotal)
