import json

data = {
    "patient_record": {
        "patient_id": "P001234",
        "first_name": "John",
        "last_name": "Doe",
        
    }
}

with open("patient.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)

print("Data has been written to patient.json")