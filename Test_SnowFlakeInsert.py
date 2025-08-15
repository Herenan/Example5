import snowflake.connector
import os

# Connection SnowFlake
conn = snowflake.connector.connect(
    user = 'APINANSUKIWNUNG',
    password = '@@AAaa5431050059',
    account = 'ZGGQGPA-FY07686',
    warehouse = 'COMPUTE_WH',
    database = 'BOOKDB',
    schema = 'PUBLIC',
    role = 'ACCOUNTADMIN'
)

# Create a cursor object
cur = conn.cursor()

try:
    # Execute a SELECT query
    cur.execute("INSERT INTO BOOKTOSCRAP (NAME, PRICE, AVAILABILITY, RATING) VALUES ('BOOK1', 250, 'In Stock', 5)")
    
    #Fetch and print the results
    for row in cur.fetchall():
        print(row)
    
    # cur.execute("CREATE or REPLACE TABLE BOOKTOSCRAP (NAME VARCHAR, PRICE INT)")
finally:
    # Close the cursor and connection
    cur.close()
    conn.close() 