a=int(input("Введите число a: "))
b=int(input("Введите число b: "))

if a==b:
    print("b-делитель a и a-делитель b")
elif a%b==0:
    print("b-делитель a")

elif a%b!=0:
    if b%a==0:
        print("a-делитель b")
    else:
        print("не делится нацело")

