confirm = 'yes'
people = []
total_age = 0
contador = 0

while confirm == 'yes':
    person = {'name' : str (input ('register one name: ').lower())}

    gender_old = str (input ('gender  F/M/NB: ')).lower()
    while gender_old != 'f' and gender_old != 'm' and gender_old != 'nb':
        gender_old = str (input ('write just the genders F/M/NB: ')).lower()
    person['gender'] = gender_old  

    gender_old = 0
    gender_old = int(gender_old)

    gender_old = int (input ('digit an age: '))
    person['age'] = gender_old
    
    people.append(person)

    confirm = input ('Do you want to continue? Yes or no? ').lower()
    while confirm != 'yes' and confirm != 'no':
        confirm = input ('Do you want to continue? Write just yes or no please. ').lower()
    if confirm == 'no':
        break

for person in people:
    total_age += person['age']

print (total_age)
print (f"Was registref {len(people)} people.")
print (f"The average age was: {total_age / len(people)}.")

for person in people:
    if person['gender'] == 'f':
        print (f'{person['name']}', end=", ")
print ('was the womans registred.\n') 
print ('\nPeople who have age above average: ',end='')
for person in people:
    if person['age'] > (total_age / len(people)):
        print (f'{person['name']}', end='-')
        contador += 1
if contador == 0:
    print ('Anybody is above average.')