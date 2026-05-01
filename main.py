while True:
    print("1. User Signup/Login \n 2. Add Product \n 3. View Products \n 4. Add to Cart \n 5. Place Order \n 6. Cancel Order \n 7. Payment History \n 8. Exit")
    choice=int(input("\n choose an option "))
    if choice==1:
        from users import User
        log_sign=int(input("1. Signup \n 2. Login "))
        if log_sign==1:
            name=input("enter name ")
            password=input("enter password ")
            user=User(name,password)
            user.signup()
        elif log_sign==2:
            name=input("enter name ")
            password=input("enter password ")
            user=User(name,password)
            user.login()
    elif choice==2:
        p_name=input("enter product name ")
        p_price=int(input("enter product price "))
        p_stock=int(input("enter stock ")) 
        from dashboard import Dashboard
        data=(p_name,p_price,p_stock)
        dashboard = Dashboard(data)
        dashboard.add_product()
    elif choice==3:
        from dashboard import Dashboard
        dashboard = Dashboard()
        dashboard.view_products()
    elif choice==4:
        user_id=int(input("enter user id "))
        p_id=int(input("enter product id "))
        quantity=int(input("enter quantity "))
        from dashboard import Dashboard
        data=(user_id,p_id,quantity)
        dashboard = Dashboard(data)
        dashboard.add_to_cart()
    elif choice==5:
        from dashboard import Dashboard
        from db_connection import cursor,connection
        cursor.execute("select * from orders")
        data=cursor.fetchall()
        for row in data:
            print(row)
        order_choice=int(input("enter order id to place order "))
        data=(order_choice,)
        dashboard=Dashboard(data)
        dashboard.place_order()
    elif choice==6:
        from dashboard import Dashboard
        from db_connection import cursor,connection
        cursor.execute("select * from orders")
        data=cursor.fetchall()
        for row in data:
            print(row)
        order_id=int(input("enter order id to cancel "))
        data=(order_id,)
        dashboard=Dashboard(data)
        dashboard.cancel_order()
    elif choice==7:
        from dashboard import Dashboard
        user_id=int(input("enter user id "))
        data=(user_id,)
        dashboard=Dashboard(data)
        dashboard.payment_history()
    elif choice==8:
        break
    else:
        print("Enter a valid option")