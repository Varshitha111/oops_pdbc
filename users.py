class User:
    def __init__(self, name, password):
        self.name = name
        self.password = password
    def signup(self):
        from db_connection import cursor,connection
        cursor.execute("insert into user(name,password) values(%s,%s)",(self.name,self.password))
        connection.commit()
        print("signup successful")
    def login(self):
        from db_connection import cursor
        cursor.execute("select * from user where name=%s and password=%s",(self.name,self.password))
        data=cursor.fetchone()
        if data:
            print("login successful")
            from dashboard import Dashboard
            dashboard = Dashboard(data)
        else:
            print("invalid credentials")