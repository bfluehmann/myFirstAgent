import json

with open("person.json", "r") as file:
    data = json.load(file)

# Print ages
for person in data["persons"]:
    print("Age: ", person["age"])

# List names
names = [person["name"] for person in data["persons"]]
print(names)

# Print 3rd name
if 3 < len(names):
    print(names[3])

person = next(
    (p for p in data["persons"] if p["id"] == 2),
    None
)
if person:
    print(person["name"])