#print numbers from 1 - 20

for value in range(1,21):
    print(value)

#list to a million and actions
mill = []
for value in range(1,1000001):
    mill.append(value)

print(min(mill))
print(max(mill))
print(sum(mill))

#make a list of multiples of 3
threes = list(range(3,30,3))
print(threes)

#list of first 10 cubes
cubes = [value ** 3 for value in range(1,11)]
print (cubes)