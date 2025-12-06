# Program łączy dwa słowniki z danymi osobowymi w jeden.

basic_data = {
   "name": "Barbara",
   "age": 21
}

advanced_data = {
   "status": "student",
   "married": False,
   "interest": ["reading", "swimming"]
}

person = basic_data.copy()

person.update(advanced_data)

print(person)