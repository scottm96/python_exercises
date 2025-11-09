favorite_places = {
    'dave' : ['accra', 'tamale', 'nii boi'],
    'sai' : ['freiburg', 'china', 'goma fetteh'],
    'rae' : ['south k', 'achimota', 'church']
}

for person, places in favorite_places.items():
    print(f'\n{person} has 3 favorite places:')
    for place in places:
        print(f'\t{place}')