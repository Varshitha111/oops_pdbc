class Dashboard:
    def __init__(self,data=None):
        print("Welcome to the Dashboard")
        self.data=data
    def add_product(self):
        from db_connection import cursor,connection
        insert_query="insert into products(product_name,price,stock) values(%s,%s,%s)"
        cursor.execute(insert_query,self.data)
        connection.commit()
        print("Product added successfully")
    def view_products(self):
        from db_connection import cursor
        cursor.execute("select * from products")
        data=cursor.fetchall()
        for row in data:
            print(row)
    def add_to_cart(self):
        from db_connection import cursor,connection
        select_query="select price from products where product_id=%s"
        cursor.execute(select_query,(self.data[1],))
        price=cursor.fetchone()[0]
        total_price=price*self.data[2]
        insert_query="insert into orders(user_id,p_id,quantity,total_price,order_date,status) values(%s,%s,%s,%s,now(),'pending')"
        cursor.execute(insert_query,self.data+(total_price,))
        connection.commit()
        print("Product added to cart successfully")
    def place_order(self):
        from db_connection import cursor,connection
        update_query="update orders set status='placed' where order_id=%s"
        cursor.execute(update_query,(self.data))
        connection.commit()
        print("Order placed successfully")
    def cancel_order(self):
        from db_connection import cursor,connection
        update_query="update orders set status='cancelled' where order_id=%s"
        cursor.execute(update_query,(self.data))
        connection.commit()
        print("Order cancelled successfully")
    def payment_history(self):
        from dashboard import Dashboard
        from db_connection import cursor
        cursor.execute("select * from orders where user_id=%s and status='placed'",(self.data,))
        data=cursor.fetchall()
        for row in data:
            print(row)