from fastapi import FastAPI
from database import get_connection

app=FastAPI(title="Customer api")

@app.get("/customers")
def get_customers(
    city:str = None,
    country:str=None,
    company:str=None,
    email:str=None,
    page:int=1,
    page_size:int=100
):
    conn=get_connection()
    cursor=conn.cursor(dictionary=True)

    query="""
    SELECT *
    From customers
    WHERE 1=1
    """

    params=[]

    if city:
        query+= """AND city=%s"""
        params.append(city)
    
    if country:
        query+= """AND country =%s"""
        params.append(country)

    if company:
        query+= """AND company =%s"""
        params.append(company)

    if email:
        query+= """AND email =%s"""
        params.append(email)

    offset=(page-1)*page_size

    query+= """LIMIT %s OFFSET %s"""

    params.append(page_size)
    params.append(offset)
    print(query)
    print(params)
    cursor.execute(query,
                   tuple(params))

    customers=cursor.fetchall()
    cursor.close()
    conn.close()

    return {
        "page":page,
        "page_size":page_size,
        "count":len(customers),
        "data":customers
    }
