a,b=map(int,input().split())

min_herons=min(a,b)
max_herons=max((a+1)//2,(b+1)//2)
print(f"{max_herons} {min_herons}")