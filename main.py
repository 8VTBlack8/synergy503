summa=int(input("Минимальная сумма инвестиций - "))
maikl=int(input("Cколько долларов у Майкла - "))
ivan=int(input("Сколько долларов у Ивана - "))
if (maikl>=summa<=ivan):
    print(2)
elif (maikl>=summa>=ivan):
    print("Mike")
elif (maikl<=summa<=ivan):
    print("Ivan")
elif ((maikl+ivan)>=summa):
    print(1)
else :
    print(0)