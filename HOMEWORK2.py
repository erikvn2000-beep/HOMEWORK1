from random import randint
import random

random_number = randint (1,10)
a=int(input ("Введіть число, перша спроба"))
if a > random_number:
    print("Менше")
elif a < random_number:
    print("Більше")
elif a == random_number:
    print("Ви вийграли це число",random_number)
    exit()
a=int(input ("Введіть число, друга спроба"))
if a > random_number:
    print("Менше")
elif a < random_number:
    print("Більше")
elif a == random_number:
    print("Ви вийграли це число",random_number)
    exit()
a=int(input ("Введіть число, третя спроба"))
if a > random_number:
    print("Менше")
elif a < random_number:
    print("Більше")
elif a == random_number:
    print("Ви вийграли це число",random_number)
print("Правильна відповідь", random_number)