#List of languages
languages = ['english', 'portuguese', 'french', 'igbo']
print(languages)

#Prints the firt item on the list
print(languages[0].title())

#Prints the last item on the list
print(languages[-1].title())

print(f'\nI would like to learn {languages[0].title()}.')

#Assigns the new value to the first index in the list of languages
languages[0] = 'arabic'
print(languages)

#Adds a new item to the list
languages.append('yoruba')
print(languages)

#Insert a new language to the front of the list
languages.insert(0, 'italian')
print(languages)

#Deletes the first item on the list permanently
del languages[0]
print(languages)

#Pops (removes) the first language in the list '(0)' and assigns it to a new variable.
popped_language = languages.pop(0)
print(languages)
print(popped_language)

#Assigns French to the difficult_language variable.
difficult_language = 'french'

#Removes the value of the variable (difficult_language) from the languages list.
languages.remove(difficult_language)
print(f"{difficult_language.title()} is too difficult to learn.")

#Permanently sorts the languages list alphabetically
languages.sort()
print(languages)

#Reverse sorts the languages list alphabetically.
languages.sort(reverse=True)
print(languages)

#Temporarily sorts the languages list alphabetically
print("\nThis is the sorted language list:")
print(sorted(languages))

#Reverse sorts the languages list
languages.reverse()
print(languages)

#Prints the length of the List (number of items in the list)
print(len(languages))

git clone https://github.com/Gclicks-F/My-project