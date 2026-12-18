user = [
    {"name": "Ali", "email": "ali@test.com", "age": 23, "phone" : "03123456789"},
    {"name": "Sara", "email": "", "age": 17, "phone" : "031"},
    {"name": "Johan", "email": "johan@test.com", "age": 30, "phone" : "03123456789"},
    {"name": "Zara", "email": None, "age": 25, "phone" : ""},
    {"name": "Bilal", "email": "bilal-test.com", "age": 16, "phone" : None},
]

def clean_users_ver1(people):
    cleaned = []
    for person in people:
        phone = person.get("phone")
        if phone and len(phone) == 11:
            cleaned.append(person)
    return cleaned

result_v1 = clean_users_ver1(user)
print(result_v1)

def clean_users_ver2(people):
    cleaned = []
    for person in people:
        email = person.get("email")
        if email and person.get("age",0) >= 21:
            cleaned.append(person)
    return cleaned

result_v2 = clean_users_ver2(user)
print(result_v2)

def clean_users_ver3(people):
    cleaned = []
    for person in people:
        email = person.get("email")
        if email and "@" in email and person.get("age",0) >= 18:
            cleaned.append(person)
    return cleaned

result_v3 = clean_users_ver3(user)
print(result_v3)
results = [result_v1,result_v2,result_v3]
import json

for index,data in enumerate(results,start=1):
    with open(f"clean_user_v{index}.json","w") as f:
        json.dump(data,f,indent=2)
        print("Saved to clean_user.json")


try:
    for index,data in enumerate(results         ,start=1):
        with open(f"no_folder/clean_user_v{index}.json","w") as f:
            json.dump(data,f,indent=2)
except FileNotFoundError:
    print("Folder does not exist, skipping save")
