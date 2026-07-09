k1, l1, m1= map(int,input().split())
k2, l2, m2= map(int,input().split())


lost_bolts=k1*l1//100
lost_nuts=k2*l2//100
remaining_bolts=k1-lost_bolts
remaining_nuts=k2-lost_nuts
unusable_bolts=lost_bolts*m1
unusable_nuts=lost_nuts*m2

if remaining_bolts>remaining_nuts:
    damage=(remaining_bolts-remaining_nuts)*m1
else:
    damage=(remaining_nuts-remaining_bolts)*m2

total_damage=unusable_bolts+unusable_nuts+damage
print(total_damage)