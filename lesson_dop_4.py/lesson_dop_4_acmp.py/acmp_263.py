n, i, j= map(int,input().split())
direct=abs(i-j)-1
reverse=n-abs(i-j)-1
result=min(direct,reverse)
print(result)