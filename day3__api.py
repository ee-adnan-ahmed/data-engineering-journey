# import requests

# url = "https://jsonplaceholder.typicode.com/users"

# try:
#     response = requests.get(url,timeout=10)
#     print("Status:",response.status_code)
#     data = response.json()
#     print("Total user:", len(data))
#     print("First user:", data[0])
# except requests.exceptions.RequestException as e:
#     print("Request fail", e)
    

import requests
import csv
import json

def fetch_users(url):
    try:
        response = requests.get(url, timeout=100)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print("API request:", e)
        return []

def clean_user(user):
    name = user.get("name", "").strip()
    email = user.get("email", "").strip().lower()
    phone = user.get("phone", "").strip()
    #safe nested dictionary acess
    city = user.get("address", {}).get("city","").strip()
    company = user.get("company",{}).get("name","").strip()

    if not name or not email or "@" not in email:
        return None
    if not  city:
        return None

    return {
        "name": name,
        "email": email,
        "phone": phone,
        "city": city,
        "company": company
    }

def main():
    url = "https://jsonplaceholder.typicode.com/users"
    users = fetch_users(url)
    print(f"Fetched {len(users)} users")

    cleaned = []
    skipped = 0 
    for user in users:
        clean = clean_user(user)
        if clean:
            cleaned.append(clean)
        else:
            skipped += 1

    #save Csv
    fieldname = ["name", "email", "phone", "city", "company"]
    
    with open("api_users_clean.csv","w",encoding="utf-8",newline="") as f:
        writer = csv.DictWriter(f,fieldnames=fieldname)
        writer.writeheader()
        writer.writerows(cleaned)

    #save json
    with open("api_users_clean.json","w",encoding="utf-8") as f:
        json.dump(cleaned,f,indent=2)

    print(f"Done. {len(cleaned)} clean, {skipped} skipped")

if __name__ == "__main__":
    main()

