#number's list.
lista = []

#var. that receive the 1st number
num_novo = int (input ('digite um número: '))
lista.append(num_novo)
#Loop for receive all 5 numbers.
for a in range (0, 4):
    num_novo = int (input ('digite um número: '))
    
    #2nd loop to pass for all existing numbers in list and test each new number and positions.
    for numero in lista:
        posicao = lista.index(numero)
        if num_novo <= numero:
            lista.insert (posicao, num_novo)
            break
    else:
        lista.append(num_novo)

#print final result.            
print (lista)     
