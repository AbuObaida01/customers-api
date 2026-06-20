import pandas as pd
import json

from validators import valid_email, valid_phone
from data_cleaner import clean_phone, clean_dates

df = pd.read_csv("customers-500000.csv")
original = len(df)
df.columns = (
    df.columns
      .str.strip()
      .str.lower()
      .str.replace(" ", "_")
)

df = df.fillna("")
df = clean_dates(df)
df.drop_duplicates(
    subset=["customer_id"],
    inplace=True
)
duplicates = original - len(df)
df["email"] = (
    df["email"]
      .astype(str)
      .str.strip()
      .str.lower()
)
before_email_validation = len(df)
df = df[df["email"].apply(valid_email)]
invalid_emails = (
    before_email_validation - len(df)
)
df["phone_1"] = df["phone_1"].apply(clean_phone)
df["phone_2"] = df["phone_2"].apply(clean_phone)
df["phone_1"] = df["phone_1"].apply(
    lambda x: x if valid_phone(x) else None
)
df["phone_2"] = df["phone_2"].apply(
    lambda x: x if valid_phone(x) else None
)
invalid_phone1 = df["phone_1"].isnull().sum()
invalid_phone2 = df["phone_2"].isnull().sum()
print(f"Total Records Read : {original}")
print(f"Duplicates Removed : {duplicates}")
print(f"Invalid Emails Removed : {invalid_emails}")
print(f"Invalid Phone1 Count : {invalid_phone1}")
print(f"Invalid Phone2 Count : {invalid_phone2}")
print(f"Final Records Processed : {len(df)}")
with open("customers-500000.json","w",encoding="utf-8") as f:
    for _, row in df.iterrows():
        json.dump(
            row.to_dict(),
            f
        )
        f.write("")
print("JSON file created")