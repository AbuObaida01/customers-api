from coustomer_p import process_customers
process_customers()

# from config import *
# import pandas as pd
# from validators import valid_email, valid_phone
# from data_cleaner import clean_phone, clean_dates
# from database import get_connection
# from upsert import batch_upsert

# conn=get_connection()
# # df=pd.read_csv("customers-500000.csv")

# original=len(df)
# #Standardizing column names

# df.columns=(
#     df.columns.str.strip().str.lower().str.replace(" ","_")
# )
# df=df.fillna("")

# df=clean_dates(df)

# print(f"Before cleaning: {original}")

# #Removing duplicate customers
# df.drop_duplicates(subset=["customer_id"],inplace=True)

# duplicates=(original-len(df))

# #Clean emails
# df["email"] = (df["email"].
#                astype(str).
#                str.strip().
#                str.lower())
# before_eV=len(df)

# df = df[df["email"].apply(valid_email)]

# invalid=(before_eV-len(df))

# df["phone_1"] = df["phone_1"].apply(clean_phone)
# df["phone_2"] = df["phone_2"].apply(clean_phone)

# df["phone_1"] = df["phone_1"].apply(
#     lambda x: x if valid_phone(x) else None
# )

# df["phone_2"] = df["phone_2"].apply(
#     lambda x: x if valid_phone(x) else None
# )

# invalid_phone1=df["phone_1"].isnull().sum()
# invalid_phone2=df["phone_2"].isnull().sum()

# print(f"After Cleaning: {len(df)}")

# cursor = conn.cursor()

# # #Upsert
# # query = """
# # INSERT INTO customers (
# #     customer_id,
# #     first_name,
# #     last_name,
# #     company,
# #     city,
# #     country,
# #     phone_1,
# #     phone_2,
# #     email,
# #     subscription_date,
# #     website
# # )
# # VALUES (
# #     %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s
# # )
# # ON DUPLICATE KEY UPDATE
# #     first_name = VALUES(first_name),
# #     last_name = VALUES(last_name),
# #     company = VALUES(company),
# #     city = VALUES(city),
# #     country = VALUES(country),
# #     phone_1 = VALUES(phone_1),
# #     phone_2 = VALUES(phone_2),
# #     email = VALUES(email),
# #     subscription_date = VALUES(subscription_date),
# #     website = VALUES(website)
# # """
# # data=[]
# # for _, row in df.iterrows():


# #     data.append(
# #         (
# #             row["customer_id"],
# #             row["first_name"],
# #             row["last_name"],
# #             row["company"],
# #             row["city"],
# #             row["country"],
# #             row["phone_1"],
# #             row["phone_2"],
# #             row["email"],
# #             row["subscription_date"],
# #             row["website"]
# #         )
# #     )

# # batch_upsert(
# #     cursor, query,data,DEFAULT_BATCH_SIZE
# # )

# conn.commit()


# print(f"Total Records Read : {original}")
# print(f"Duplicates Removed : {duplicates}")
# print(f"Invalid Emails Removed : {invalid}")
# print(f"Invalid Phone1 Count : {invalid_phone1}")
# print(f"Invalid Phone2 Count : {invalid_phone2}")
# print(f"Final Records Processed : {len(df)}")
# print(f"Batch Size Used : {DEFAULT_BATCH_SIZE}")


# cursor.close()
# conn.close()

