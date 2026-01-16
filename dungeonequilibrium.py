n = int(input())
a = list(map(int, input().split()))

l = list(set(a))

N = 0

for i in l:
    if a.count(i) < i:
        N += a.count(i)
    elif a.count(i) > i:
        N += a.count(i)-i
    else:
        continue

print(N)
