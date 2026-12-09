#The dictionary with name, goals and matches
profile = {'footballer' : str (input ("Hello, new player! what's your name? ")), 
'match' : int (input ("How many matches have you ever played? ")),
'goals' : []}

#How many goals the player has in each match
for n in range (profile['match']):
    gols = int (input (f"how many goals were scored in the match {n}? "))
    profile['goals'].append(gols)

#the total of goals
total = sum(profile['goals'])

print (f'Okay! I got the result, {profile['footballer']}!')
print (f'You have played {profile['match']} matches with {profile['goals']} goals in each one')
print (f'Your total of goals are/is {total}!')