#guest list and invites

invitees = ['mikey', 'andrea', 'tammy']

print(f'dear {invitees[0]}, you are invited to my dinner')
print(f'dear {invitees[1]}, you are invited to my dinner')
print(f'dear {invitees[2]}, you are invited to my dinner')

print(f'\nunfortunately, {invitees[2]} cannot make it')

#replacing a guest

invitees[2] = 'freda'
print('\n')
print(f'dear {invitees[0]}, you are invited to my dinner')
print(f'dear {invitees[1]}, you are invited to my dinner')
print(f'dear {invitees[2]}, you are invited to my dinner')

print('\n Guys i have found a bigger table')

#adding new guests

invitees.insert(0, 'vix')
invitees.insert(1, 'chen')
invitees.append('chris')

print(f'dear {invitees[0]}, you are invited to my dinner')
print(f'dear {invitees[1]}, you are invited to my dinner')
print(f'dear {invitees[2]}, you are invited to my dinner')
print(f'dear {invitees[3]}, you are invited to my dinner')
print(f'dear {invitees[4]}, you are invited to my dinner')
print(f'dear {invitees[5]}, you are invited to my dinner')

#removing some guests

print(f'\n unfortunately for some reasons i can only invite two people to the dinner')

print(f'\nsorry {invitees.pop()}, i am sorry but i cannot invite you to dinner')
print(f'sorry {invitees.pop()}, i am sorry but i cannot invite you to dinner')
print(f'sorry {invitees.pop()}, i am sorry but i cannot invite you to dinner')
print(f'sorry {invitees.pop()}, i am sorry but i cannot invite you to dinner')


print(f'\ndear, {invitees[0]}, you are still invited to dinner')
print(f'dear, {invitees[1]}, you are still invited to dinner')


#delete elements from the list

del invitees[0]
del invitees[0]

print(invitees)