def area(width, length):
    total = width * length
    print (f"The area of the land {width}X{length} is: {total}")

print (f"{' '*9}Land control")
print ('-'*30)

wid = float(input("What is the plot land's width? "))
leng = float(input("What is the plot land's length? "))
area(wid, leng)