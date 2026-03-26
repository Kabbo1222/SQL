import sqlite3
import pandas as pd



conn = sqlite3.connect('library.sqlite')
print("Database Connect")

conn.execute("""
CREATE TABLE IF NOT EXISTS BOOKS (
    ID INTEGER PRIMARY KEY ,
    TITLE TEXT NOT NULL,
    AUTHOR TEXT NOT NULL,
    PRICE REAL,
    YEAR INTEGER
)
""")

print("TABLE CREATED")


conn.execute("INSERT INTO BOOKS(TITLE,AUTHOR,PRICE,YEAR) VALUES ('PYTHON BASICS','JHON DOE',200,2021)")
conn.execute("INSERT INTO BOOKS(TITLE,AUTHOR,PRICE,YEAR) VALUES ('MY CAREER','BILLIE EILISH',1500,2027)")
conn.execute("INSERT INTO BOOKS(TITLE,AUTHOR,PRICE,YEAR) VALUES ('PHYSICS' ,'PEWDI PIE',500,2026)")

conn.commit()

print("data inserted")

df = pd.read_sql("SELECT * FROM BOOKS",conn)
print("\nALL Books:")
print(df)

df2 = pd.read_sql("SELECT * FROM BOOKS WHERE PRICE >400",conn)
print("\nBooks with price > 400:")
print(df2)