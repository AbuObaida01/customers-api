import re


#Validate emails
def valid_email(email):
    pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
    return bool(re.match(pattern, str(email)))



#Phone validation
def valid_phone(phone):
    if phone is None:
        return False

    return len(phone) >= 10