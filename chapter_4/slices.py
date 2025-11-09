#list of pizza flavors and do some slice operations

pizzas = ['chicken', 'beef', 'cheese', 'bbq', 'veggie', 'pineapple']

print('The first three flavors on the menu are:')
for pizza in pizzas[:3]:
    print(f'\t{pizza}')


print('The last three flavors on the menu are:')
for pizza in pizzas[-3:]:
    print(f'\t{pizza}')