import snowflake.connector
import os

# Connection SnowFlake
conn = snowflake.connector.connect(
    user = os.getenv("USER_NME"),
    password = os.getenv('PASSWORD'),
    account = 'ACCOUNT',
    warehouse = 'WAREHOUSE',
    database = 'DATABASE',
    schema = 'SCHEMA',
    role = 'ACCOUNTADMIN'
)

# Create a cursor object
cur = conn.cursor()

try:
    # Execute a SELECT query
    cur.execute("SELECT * FROM BOOKTOSCRAP LIMIT 10")
    
    #Fetch and print the results
    for row in cur.fetchall():
        print(row)
    
    # cur.execute("CREATE or REPLACE TABLE BOOKTOSCRAP (NAME VARCHAR, PRICE INT)")
finally:
    # Close the cursor and connection
    cur.close()
    conn.close() 