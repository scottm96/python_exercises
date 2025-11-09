#create an empty list to store aliens
aliens = []

#a loop to create dictionaries for aliens. on the 5th alien, change the alien stats
for alien_num in range(30):
    if alien_num % 5 == 0:
        new_alien = {'color' : 'red' , 'points' : '10', 'speed' : 'fast'}
        aliens.append(new_alien)
    else:
        new_alien = {'color' : 'green' , 'points' : '5', 'speed' : 'slow'}
        aliens.append(new_alien)

#show the first 10 aliens
for alien in aliens[:11]:
    print(alien)

print(len(aliens))