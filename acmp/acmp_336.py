s=input()


current_floor = 0
min_floor = 0
max_floor = 0

for i in s:
    if i == '1':
        current_floor += 1
    elif i == '2':
        current_floor -= 1
    
    
    if current_floor > max_floor:
        max_floor = current_floor
    if current_floor < min_floor:
        min_floor = current_floor

total_floors = max_floor - min_floor + 1
print(total_floors)