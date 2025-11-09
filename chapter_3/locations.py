#list of locations 

locations = ['baltimore', 'queens', 'burmingham', 'feyenoord']

#print list

print(locations)

#print list in temporary alphabetical order

print(sorted(locations))

#list still in original order

print(locations)

#reverse alphabetical order temporarily

print(sorted(locations, reverse=True))

#list still in original order

print (locations)

#reverse order of the original list

locations.reverse()
print(locations)

#bring back to original order

locations.reverse()
print(locations)

#sort in alphabeticla order permanently

locations.sort()
print(locations)

#sort in reverse alphabeical order

locations.sort(reverse=True)
print(locations)