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
    elif choice == "3":
        bet = int(input("введите ставку: "))
    
        if bet > balanse:
            print("недостаточно средств")
        else:
            balanse -= bet

            a = random.randint(1, 9)
            b = random.randint(1, 9)
            c = random.randint(1, 9)

            print(f"выпало: {a}{b}{c}")
            
            win = 0 
            if a==b==c:
                win = bet*5
                print("поздравляем! выпало три одинаковых числа")
            elif a == b or a==c or b == c:
                win = bet*2
                print("отлично! выпало 2 из 3")
            else:
                print("проигрыш")
        
        if win > 0:
            balanse += win
            print(f"за игру вы получили {win} монет")
            print(f"теперь ваш баланс = {balanse} монет")
    if choice == "4":
            print(f"вы вывели {balanse} монет. игра окончена")
            break