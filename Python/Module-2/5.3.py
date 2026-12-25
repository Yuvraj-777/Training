# iterate over dictionary methods
# iterate keys
d = {"a":1, "b": 2}
for key in d:
  print(key)

# iterate values
for value in d.values():
  print(value)

# iterate over key and value
for key, value in d.items():
  print(key, value)

# nested dictionary

data = {
  "student": {
    "name": "Yuvraj",
    "age": 22
  }
}

print(data["student"])
print(data["student"]["name"])