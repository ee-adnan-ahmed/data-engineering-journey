user = [
    {"name": "Ali", "email": "ali@test.com", "age": 23},
    {"name": "Sara", "email": "", "age": 17},
    {"name": "Johan", "email": "johan@test.com", "age": 30},
    {"name": "Zara", "email": None, "age": 25},
    {"name": "Bilal", "email": "bilal@test.com", "age": 16},
]

def clean_users(people):
    cleaned = []
    for person in people:
        email = person["email"]
        if email and email != "" and person["age"] >= 18:
            cleaned.append(person)
    return cleaned

result = clean_users(user)
print(result)

import json

with open("clean_user.json","w") as f:
    json.dump(result,f,indent=1)

print("Saved to clean_user.json")

try:
    with open("nofolder/clean.json", "w") as f:
        json.dump(result,f,indent=2)
        print("Saved")
except FileNotFoundError:
    print("Folder does not exist, skipping save")
