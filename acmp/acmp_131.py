n = int(input())
zil = []
for i in range(n):
    zil.append(list(map(int, input().split())))
mx_age = 0
mx_in = 0
for i in range(len(zil)):
    if zil[i][1] == 1 and zil[i][0] > mx_age:
        mx_age = zil[i][0]
        mx_in = i+1

print(mx_in if mx_age != 0 else -1)