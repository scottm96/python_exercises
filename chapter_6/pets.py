pots = {
    'animal' : 'armadillo',
    'owner' : 'lily',
}
    
rick = {
    'animal' : 'hamster',
    'owner' : 'kyle',
}

brian = {
    'animal' : 'dog',
    'owner' : 'peter',
}
 
pets = [pots, brian, rick]


for pet in pets:
    print(f"{pet['owner'].title()} has a pet {pet['animal']}")
