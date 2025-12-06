# Ten program wyświetla dane osoby, następnie je zmienia i dodaje nowe informacje.

person = {
   "name": "Marek",
   "surname": "Banach",
   "age": 25,
   "hobby": ["swimming", "excursions"],
   "married": True,
   "phone": {"landline": "123444321", "mobile": "777888999"}
}

print(person["name"])
print(person["hobby"])
print(person)

person["surname"] = "Nowak"
person["married"] = False
person["gender"] = "mężczyzna"
person["hobby"].append("rower")
person["phone"]["work"] = "313131444"

for key, value in person.items():
   print(f"{key} : {value}")