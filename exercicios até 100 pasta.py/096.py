def area(l, c):
    a = l * c
    print (f"A área do terreno {l}X{c} é de: {a}")

print ("         Land control")
print ('-'*30)

l = float(input("What is the plot land's width? "))
c = float(input("What is the plot land's length? "))
area(l, c)