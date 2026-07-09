k = int(input())
mas_osn = list(input().split())
k_pod = int(input())
mas_pod = []
for i in range(k_pod):
    i, j = map(int, input().split())
    mas_pod.append([i, j])
for i in mas_pod:
    for j in range(i[0], i[1]+1):
        print(mas_osn[j-1], end = " ")
    print()