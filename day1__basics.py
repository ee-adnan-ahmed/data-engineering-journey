# Day 1: Functions + Dict/List practice

users = [
    {"name": "Ali", "age": 22, "city": "Lahore"},
    {"name": "Sara", "age": 17, "city": "Karachi"},
    {"name": "John", "age": 30, "city": "New York"},
    {"name": "Zara", "age": 25, "city": "Islamabad"},
]

# 1. Filter adults (age >= 18)
def get_adults(people):
    return [person for person in people if person["age"] >= 18]

# 2. Get names only
def get_names(people):
    return [person["name"] for person in people]

# 3. Group by city
def group_by_city(people):
    result = {}
    for person in people:
        city = person["city"]
        if city not in result:
            result[city] = []
        result[city].append(person["name"])
    return result

# 4. Safely get a key with default
def safe_get(person, key, default="Unknown"):
    return person.get(key, default)

# 5. Merge two dictionaries
def merge_dicts(dict1, dict2):
    return {**dict1, **dict2}

if __name__ == "__main__":
    print("Adults:", get_adults(users))
    print("Names:", get_names(users))
    print("Grouped by city:", group_by_city(users))
    print("Safe get:", safe_get(users[0], "email"))
    print("Merged:", merge_dicts({"a": 1}, {"b": 2}))