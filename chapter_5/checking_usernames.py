current_users = ['Keith', 'Tess', 'Carl', 'Patty', 'Rese', 'Lila']

new_users = ['Patty', 'Eric', 'Wheaton', 'Kay', 'Tammy']

for new_user in new_users:
    if new_user in current_users:
        print('Enter another username')
    else:
        print(f'{new_user} is available')