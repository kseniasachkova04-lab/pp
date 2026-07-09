s = str(input())

i = 0
max_len = 0

for ch in s:
    if ch == '0':
        i += 1
    else:
        if i > max_len:
            max_len = i
        i = 0

if i > max_len:
    max_len = i
print(str(max_len))
