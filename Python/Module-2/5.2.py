person = {
  "name": "Yuvraj",
  "age": 22,
  "nationality": "IndianW"
}

# get() method to retrieve value
print(person.get("name"))
print(person.get("name"))
print(person.get("city", "Naah"))

# key() used to get all keys
print(person.keys())

# values() is used to get all values
print(person.values())

# items() it is used to retturn all pair as tuple
print(person.items())

# update* it is sued to modiify or add values
person.update({"age": 22, "country": "United States of America"})
print(person)

# pop() remove a key
rem = person.pop('nationality')
print(rem)

# clear empty the dictionary
person.clear()
print(person)