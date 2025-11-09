available_toppings = ['cheese', 'peppers', 'pork', 'eggs']
requested_toppings = ['cheese', 'mushrooms', 'eggs', 'pineapples']

for topping in requested_toppings:
    if topping in available_toppings:
        print(f'adding {topping}')
    else: 
        print(f'sorry we do not have {topping}')

print('\nyour order is ready')