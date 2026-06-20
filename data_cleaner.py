import pandas as pd
import re

def clean_phone(phone):
    if pd.isna(phone):
        return None
    phone=str(phone)

    phone=re.sub(r'x.*','',phone,flags=re.I)
    phone=re.sub(r'\D','',phone)

    return phone

def clean_dates(df):
    df["subscription_date"] = pd.to_datetime(
        df["subscription_date"],
        errors="coerce"
    )

    df["subscription_date"] = (
        df["subscription_date"]
        .dt.strftime("%Y-%m-%d")
    )

    return df