cities = {
    'Accra' : {
        'country' : 'ghana',
        'population' : '8 million',
        'fact' : 'accra is the capital city of ghana'
    },

    'Paris' : {
        'country' : 'france',
        'population' : '22 million',
        'fact' : 'paris is the capital city of france'
    },

    'Wuhan' : {
        'country' : 'china',
        'population' : '311 million',
        'fact' : 'wuhan is a beautiful city in china'
    },
}


for city, details in cities.items():
    print(f'\nHere are some details about {city}')
    for info, value in details.items():
        print(f'\t{info.upper()}        {value.title()}')