from random import randint
Random_List_Number= []
len_array = int(input('Plz Enter size of array :  \n'))
while len(Random_List_Number) < len_array :
    Randon_number = randint (0,len_array)
    if Randon_number not in Random_List_Number :
        Random_List_Number.append(Randon_number)


print('Your Array is :\n\t ', Random_List_Number)
