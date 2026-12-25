# Creating Dictionary
data = {
  "name": "Yuvraj",
  "nationality": "Indian"
}
# other way
data2 = dict(name="Yuvraj",age=22)
# Reading the dictionary values
print(data)
print(data2)

# accessing value in dictionary
print(data["name"])
print(data2.get("age"))

# adding andd updating items in dictionary
data["laptop"] = "acer"
data["name"] = "Anmol"

print(data)