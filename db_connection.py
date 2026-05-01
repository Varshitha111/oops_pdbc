import mysql.connector as con
connection=con.connect(
    host="localhost",
    user="root",
    database="pdbc_project",
    password="root"
)
cursor=connection.cursor()
print("connection successful")