favorite_languages = {
    'Jen' : 'C',
    'Chloe' : 'Rust',
    'Max' : 'Go',
    'Peter' : 'Python',
    'Summer' : 'Rust',
    'Casey' : 'Python',
    'Oliver' : 'Javascript',
    'Peyton' : 'Ruby',
    'Lila' : 'Typescript',
    'Vicky' : 'Go',
    'Joe' : 'C'
}

required_persons = ['Jenson', 'Max', 'Vicky', 'Paul', 'Adrian', 'Summer', 'Lila', 'Anais']

for person in required_persons:
    if person in favorite_languages.keys():
        print(f'hello {person}, thank you for taking the poll')
    else:
        print(f'\t{person}, please you are required to take the poll')


for lang in favorite_languages.values():
    print(lang)

print('\n')

for lang in set(favorite_languages.values()):
    print(lang)