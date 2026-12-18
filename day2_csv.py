# import csv 

# with open("messy_client.csv","r", encoding="utf-8",newline="") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         print(row)

import csv 

def clean_row(row):
    name = row.get("name","").strip()
    email = row.get("email","").strip()
    phone = row.get("phone","").strip()
    age_raw = row.get("age","").strip()
    spend_raw = row.get("spend","").strip()

    #age converting safely
    try:
        age = int(age_raw)
    except ValueError:
        return None

    #convert spent safely
    try:
        spend = float(spend_raw) if spend_raw else 0.0
    except ValueError:
        spend = 0.0

    # RULES
    if not email or "@" not in email:
        return None
    if not phone or len(phone) != 11 or not phone.isdigit():
        return None
    if age < 18:
        return None

    return {
        "name": name,
        "email": email,
        "age": age,
        "phone": phone,
        "spend": spend
    }

def main():
    cleaned = []
    skipped = 0
    try:
        with open("messy_client.csv", "r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                clean = clean_row(row)
                if clean:
                    cleaned.append(clean)
                else:
                    skipped += 1
    except FileNotFoundError:
        print("messy_client.csv not found!")
        return

    #save clean CSV
    fieldnames = ["name","email", "age", "phone", "spend"]
    with open("clean_client.csv","w", encoding="utf-8",newline="") as f:
        writer = csv.DictWriter(f,fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(cleaned)

    #Save clean JSON
    import json
    with open("clean_clients.json","w", encoding="utf-8") as f:
        json.dump(cleaned, f, indent=2)

    print(f"Done. {len(cleaned)} clean, {skipped} skipped ")

if __name__ == "__main__":
    main()