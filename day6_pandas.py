# import pandas as pd

# df = pd.read_csv("messy_client.csv")
# print(df.head())
# print(df.info())
# print(df.columns)


import pandas as pd  

df = pd.read_csv("messy_client.csv", dtype={"phone": str})

# clean str (strip spaces,lowercase email)
df["name"] = df["name"].fillna("").astype(str).str.strip()
df["email"] = df["email"].fillna("").astype(str).str.strip().str.lower()
df["phone"] = df["phone"].fillna("").astype(str).str.strip()

#converting age  safely  bad values NaN then drop
df["age"] = pd.to_numeric(df["age"], errors="coerce")
df["spend"] = pd.to_numeric(df["spend"], errors="coerce").fillna(0.0)

#3. Validating filter
df = df[df["email"].notna() & df["email"].str.contains("@", na=False)]
df = df[df["phone"].str.isdigit() & (df["phone"].str.len() == 11)]
df = df[df["age"].notna() & (df["age"] >= 18)]

# Average spend by clean vs any other column? Let's just summarize:
print("Total rows:", len(df))
print("Average age:", df["age"].mean())
print("Total spend:", df["spend"].sum())
print("Top 3 spenders:")
print(df.sort_values("spend", ascending=False).head(3)[["name", "spend"]])

#4 save clean output
df.to_csv("clean_client_pandas.csv", index= False)
df.to_json("clean_client_pandas.json", orient="records", indent=2)

print(f"Done. {len(df)} clean rows saved.")