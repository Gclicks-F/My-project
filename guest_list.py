#Guestlist for dinner
guest_list = ['usman', 'lord', 'jems', 'melvin']


#Message inviting everyone on the guestlist to dinner
print (f"Hello {guest_list[0].title()}, I would like to invite you to dinner.")
print (f"Hello {guest_list[1].title()}, I would like to invite you to dinner.")
print (f"Hello {guest_list[2].title()}, I would like to invite you to dinner.")
print (f"Hello {guest_list[3].title()}, I would like to invite you to dinner.")

print (f"{guest_list[0]} cannot make the dinner.")

guest_list[0] = 'alex'

#Message inviting everyone on the guestlist to dinner
print (f"\nHello {guest_list[0].title()}, I would like to invite you to dinner.")
print (f"Hello {guest_list[1].title()}, I would like to invite you to dinner.")
print (f"Hello {guest_list[2].title()}, I would like to invite you to dinner.")
print (f"Hello {guest_list[3].title()}, I would like to invite you to dinner.")

print("\nHello everyone I have actually found a bigger table.")

#Adding a guest to the beginning, middle and end of the guest list
guest_list.insert(0, 'david')
guest_list.insert(2, 'mark')
guest_list.append('kester')

#Message inviting everyone on the guestlist to dinner
print (f"\nHello {guest_list[0].title()}, I would like to invite you to dinner.")
print (f"Hello {guest_list[1].title()}, I would like to invite you to dinner.")
print (f"Hello {guest_list[2].title()}, I would like to invite you to dinner.")
print (f"Hello {guest_list[3].title()}, I would like to invite you to dinner.")
print (f"Hello {guest_list[4].title()}, I would like to invite you to dinner.")
print (f"Hello {guest_list[5].title()}, I would like to invite you to dinner.")
print (f"Hello {guest_list[6].title()}, I would like to invite you to dinner.")

print("\nApologies everyone it seems I can only invite two guests for dinner.")

#Assigning the uninvited guest, from the end of the list, to the variable popped_guest and uninviting them
popped_guest = guest_list.pop()
print (f"\nI'm terribly sorry {popped_guest.title()}, I can't invite you to dinner anymore.")

popped_guest = guest_list.pop()
print (f"\nI'm terribly sorry {popped_guest.title()}, I can't invite you to dinner anymore.")

popped_guest = guest_list.pop()
print (f"\nI'm terribly sorry {popped_guest.title()}, I can't invite you to dinner anymore.")

popped_guest = guest_list.pop()
print (f"\nI'm terribly sorry {popped_guest.title()}, I can't invite you to dinner anymore.")

popped_guest = guest_list.pop()
print (f"\nI'm terribly sorry {popped_guest.title()}, I can't invite you to dinner anymore.")

#Informing the remaining guests that they're still invited
print(f"\nHello {guest_list[0].title()}, you're still invited to dinner.")
print(f"\nHello {guest_list[1].title()}, you're still invited to dinner.")

#Deleting the remaining guests from the list
del guest_list[0]
del guest_list[0]

#Printing an empty list
print(guest_list)