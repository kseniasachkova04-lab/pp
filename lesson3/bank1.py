money=1000
percent=10
year=5

i=0
while i<year:
    i+=1
    money=money+(money*percent/100)

    print(f"текущий год={i} текущий вклад={money:.2f}")
