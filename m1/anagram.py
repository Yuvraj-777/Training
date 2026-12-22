str1 = input("Enter the first string: ")
str2 = input("Enter the second string: ")
check = {}
ana = True
for i in range(len(str1)):
    ch = str1[i]
    check.update({ch: check.get(ch, 0)+1})

for i in range(len(str2)):
    ch = str2[i]
    if(ch in check):
        check.update({ch: check.get(ch, 0)-1})
    if(check.get(ch) < 0):
        ana = False
        break

if(ana):
    print("Strings are an anagram")
else:
    print("Strings are not an anagram")