# Cantor Diagonal

N = int(input())

used_keys = []

for _ in range(N):
    k = input()
    used_keys.append(k)

new_key = ""

for i in range(N):
        if  used_keys[i][i] == "0":
            new_key += "1"
        else:
            new_key += "0"

print(new_key)


            
