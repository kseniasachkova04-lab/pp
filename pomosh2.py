import random 

balanse = 0 

print("привет! это игра однорукий бандит")
print( f"ваш начальный баланс = {balanse}: ")

while True:
    print("1 - показать баланс")
    print("2 - пополнить баланс")
    print("3 - сыграть")
    print("4 - вывести деньги и закончить игру")

    choice = input("выберите действие: " )
    
    if choice == "1":
        print( f"ваш баланс: {balanse} ")
    
    elif choice == "2": 
        amount = int(input("введите сумму пополнения баланса:"))
        if amount > 0:
            balanse += amount
            print(f"баланс пополнен. на вашем счету: {balanse} ")       
        else: 
            print("ошибка, сумма должна быть больше 0")
