# Ten program oblicza listę nieobecnych uczniów, odejmując grupę obecnych od wszystkich.

all_students = {"Alice", "John", "Sara", "Bob"}
attended_students = {"Alice", "Bob"}

absent_students = all_students - attended_students

print(absent_students)