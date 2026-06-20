import json

from database import get_connection

def process_customers():

    conn = get_connection()
    cursor = conn.cursor()
    inserted_count = 0
    updated_count = 0
    skipped_count = 0
    total_records = 0

    with open("customers-500000.json","r",encoding="utf-8") as file:

        for line in file:
            total_records += 1
            if total_records>10:
                break
            customer = json.loads(line)
            customer_id = customer["customer_id"]
            cursor.execute(
                """
                SELECT
                    customer_id,
                    first_name,
                    last_name,
                    company,
                    city,
                    country,
                    phone_1,
                    phone_2,
                    email,
                    subscription_date,
                    website
                FROM customers
                WHERE customer_id = %s
                """,
                (customer_id,)
            )
            existing_customer = cursor.fetchone()
            if existing_customer is None:
                insert_query = """
                INSERT INTO customers (
                    customer_id,
                    first_name,
                    last_name,
                    company,
                    city,
                    country,
                    phone_1,
                    phone_2,
                    email,
                    subscription_date,
                    website
                )
                VALUES (
                    %s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s
                )
                """
                cursor.execute(
                    insert_query,
                    (
                        customer["customer_id"],
                        customer["first_name"],
                        customer["last_name"],
                        customer["company"],
                        customer["city"],
                        customer["country"],
                        customer["phone_1"],
                        customer["phone_2"],
                        customer["email"],
                        customer["subscription_date"],
                        customer["website"]
                    )
                )
                inserted_count += 1
            else:
                db_customer = {
                    "customer_id": existing_customer[0],
                    "first_name": existing_customer[1],
                    "last_name": existing_customer[2],
                    "company": existing_customer[3],
                    "city": existing_customer[4],
                    "country": existing_customer[5],
                    "phone_1": existing_customer[6],
                    "phone_2": existing_customer[7],
                    "email": existing_customer[8],
                    "subscription_date": str(existing_customer[9]),
                    "website": existing_customer[10]
                }
                if customer != db_customer:
                    for key in customer:
                        if customer.get(key) != db_customer.get(key):
                            print(f"Customer ID: {customer_id}")
                            print(f"Field: {key}")
                            print(f"JSON : {customer.get(key)}")
                            print(f"DB: {db_customer.get(key)}")
                            break
                    update_query = """
                    UPDATE customers
                    SET
                        first_name=%s,
                        last_name=%s,
                        company=%s,
                        city=%s,
                        country=%s,
                        phone_1=%s,
                        phone_2=%s,
                        email=%s,
                        subscription_date=%s,
                        website=%s
                    WHERE customer_id=%s
                    """
                    cursor.execute(
                        update_query,
                        (
                            customer["first_name"],
                            customer["last_name"],
                            customer["company"],
                            customer["city"],
                            customer["country"],
                            customer["phone_1"],
                            customer["phone_2"],
                            customer["email"],
                            customer["subscription_date"],
                            customer["website"],
                            customer["customer_id"]
                        )
                    )
                    updated_count += 1
                else:
                    skipped_count += 1
            if total_records % 1000 == 0:
                conn.commit()
                print(
                    f"Processed {total_records} records"
                )
    conn.commit()
    print()
    print("Summary")
    print(f"Total Records : {total_records}")
    print(f"Inserted : {inserted_count}")
    print(f"Updated : {updated_count}")
    print(f"Skipped : {skipped_count}")
    cursor.close()
    conn.close()
