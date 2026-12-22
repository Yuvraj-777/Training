str = input("Enter a string: ")
characters = {}
for i in range(len(str)):
    ch = str[i]
    characters.update({ch: characters.get(ch, 0)+1})
    if(characters.get(ch) == None):
        characters.update({ch: 1})

print(characters)