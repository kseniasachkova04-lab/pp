import random

comp_number=0
user_number=0
tries=0

left_side=1
right_side=100

comp_number=random.randint(left_side,right_side)
print(f"я загадал число от {left_side} до {right_side}, попропуй угадать")



while user_number!=comp_number:
    is_correct_input=False
    tries+=1
    while is_correct_input==False:
        user_number=int(input(f"попытка №{tries} -введи число от {left_side} до {right_side}: "))
        if user_number==999:
            print(f"введен секретный ключ. загаданное число={comp_number}")
            is_correct_input=True
        
        elif user_number>=left_side and user_number<=right_side:
            is_correct_input=True
        else:
            print(f"ошибка ввода, вы вышли за границы отреза от {left_side} до {right_side}")
        

    if user_number<comp_number:
        print("введи побольше")
        left_side=user_number
    elif user_number>comp_number:
        print("введи поменьше")
        right_side=user_number


print("поздравляем, вы угадали")
print(f"вам понадобилось попыток: {tries}")

if 1<=tries<=3:
    print("вам тупо повезло")
elif 4<=tries<=7:
    print("вы гений")
elif 8<=tries<=11:
    print("неплохо")
elif 12<=tries<=15:
    print("тренируйся")
else:
    print("сочувствую")

