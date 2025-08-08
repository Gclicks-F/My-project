#List of locations i would like to visit
locations = ['maldives', 'portugal', 'bali', 'america', 'brazil']

print(locations)

#Temporarily sorting the list of locations in alphabetical order
print("\nHere is the sorted list:")
print(sorted(locations))

#The original list unchanged.
print("\nHere is the original list:")
print(locations)

#Reversing the list of locations.
locations.reverse()

print("\nHere is the reversed list:")
print(locations)

#Reversing the list of locations back to the original
locations.reverse()

print("\nHere is the original list:")
print(locations)

#Permanently sorting the list of locations in alphabetical order
locations.sort()

print("\nHere is the sorted list:")
print(locations)

#TemPermanently reverse sorting the list of locations in reverse alphabetical order
locations.sort(reverse=True)

print("\nHere is the reverse sorted list:")
print(locations)