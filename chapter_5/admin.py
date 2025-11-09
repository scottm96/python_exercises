users = ['Keith', 'Tess', 'Carl', 'Patty', 'Admin', 'Lila']

if users:
    for user in users:
        if user.lower() == 'admin':
            print('Hello Admin, would you like to see a status report')
        else:
            print(f'hello, {user}')
else:
    print('we need to find some users')