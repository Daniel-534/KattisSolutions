r, c = map(int, input().split())
s = int(input())
L = []
for _ in range(r):
    a = list(map(int, input().split()))
    L.append(a)

contador = 0

for i in range(1, r-1):
    for j in range(1,c-1):
            if L[i][j] == s:
                esquinas = L[i-1][j-1] + L[i+1][j-1] + L[i-1][j+1] + L[i+1][j+1]
                if esquinas % s == 0:
                    contador += 1
                else:
                    continue

print(contador)
