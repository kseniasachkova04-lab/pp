n=int(input("Введите кол-во секунд: "))

hours=n//3600

mins=(n%3600)//60

secs=n%60

print(f"С начала суток прошло: {hours} ч. {mins} мин. {secs} сек.")