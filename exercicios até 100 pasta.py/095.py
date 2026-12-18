list_profiles = []
confirm = 'yes'
counter = 0

while confirm == 'yes':
    profile = {'name' : str (input ("Hello, what's the player's name? ")), 
    'match' : int (input ("How many matches played? ")),
    'goals' : []}

    for n in range (profile['match']):
        gols = int (input (f"How many goals were scored in the match {n}? "))
        profile['goals'].append(gols)
    
    list_profiles.append(profile)
    
    confirm = input ('Do you wanna continue? yes/no: ').lower()

for profile in list_profiles:
    total = sum(profile['goals'])
    print (f'number: {counter}; name: {profile['name']}; matches: {profile['match']}; total: {total}.\n')
    counter += 1

counter = 1
player = 0
confirm = input (f'Do you want see the matches? Yes or no? ').lower()

while confirm == 'yes':
    counter = 0

    player = int (input ('Wich player do you wanna peak (number)? '))
    if player >= len(list_profiles):
        while player >= len(list_profiles):
          player = int (input ('Wich player do you want to peak? Choose a existent number: '))  

    print (f'{list_profiles[player]['name']}:')
    for goal in list_profiles[player]['goals']:
        print (f'Match {counter} = {goal} goal(s)')
        counter += 1

    confirm = input (f'Do U wanna continue? Yes or no? ').lower()
print ('Thank you! ')