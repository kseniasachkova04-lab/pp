k, n = map(int, input().split())
stroka = n % k if n%k != 0 else k
s = n - stroka
print(s//k + 1, stroka)
