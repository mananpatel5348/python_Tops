stock = {} # main stock
cart = {} 


menu = """
                MENU 
            press 1 for Product Manager 
            press 2 for customer 
            press 3 for exit
        """
status = True
while status:        
    print(menu)
    
    choice = int(input("Enter your role : "))
    if choice  == 1:
        print("Welcome to product mmanagement department ") 
        product_manager_menu = """
                                    MENU 
                        1) Add product 
                        2) View Product 
                        3) Delete Product
                        4) exit 
                    """
        manager_flag = True 
        while manager_flag:
            sub_dict = {} # in detailed dictionary 
            
            print(product_manager_menu)
            manager_choice = int(input("Enter your choice : "))
            if manager_choice == 1:
                product_name = input("Enter product name : ")
                qty = int(input("Enter no. box Qty : "))
                price = int(input("Enter price : "))
                
                if product_name in stock.keys():
                    sub_dict["Qty"] = stock[product_name]["Qty"] + qty
                    sub_dict["price"] = price
                else:
                    sub_dict["Qty"] = qty 
                    sub_dict["price"] = price
                    
                stock[product_name] = sub_dict
                print(stock)
            
            elif manager_choice == 2:
                print("view product : ")

                print("product name  \t\t  Qty  \t\t  price")
                for k in stock.keys():
                    print(f"{k}   no of boxes Qty.  {stock[k] ["Qty"]}  per box price : Rs.{stock[k] ["price"]}")
            elif manager_choice == 3:
                product_name = input("enter product name which one to remove you : ")
                if product_name in stock.keys():
                    stock.pop(product_name) 
            elif manager_choice == 4:
                manager_flag = False
            
    elif choice ==2:
        print("Welcome to customer department")
        customer_menu = """
                                MENU
                    1) view all product
                    2) Buy product
                    3) View cart
                    4) Exit
        """
        customer_flag = True
        while customer_flag:
            print(customer_menu)
            customer_choice = int(input("Enter your choice : "))
            if customer_choice == 1:
                print("view all products")
                print("product name  \t\t  Qty  \t\t  price")
                if stock == {}:
                    print("No products available")
                else:
                    for k in stock.keys():
                        print(f"{k}   no of boxes Qty.  {stock[k] ["Qty"]}  per box price : Rs.{stock[k] ["price"]}")
            
            elif customer_choice == 2:
                print("purchase department")
                product_name = input("enter the product you wish to purchase : ")
                if product_name in stock.keys():
                    Qty = int(input("Enter qty : "))

                    if stock[product_name]["Qty"] >= Qty:
                        if product_name in cart.keys():
                            cart[product_name]["Qty"] += Qty
                        else:
                            cart_dict = {}
                            cart_dict["Qty"] = Qty
                            cart_dict["price"] = stock[product_name]["price"]
                            cart[product_name] = cart_dict

                        print("successfully purchesed")
                        stock[product_name]["Qty"] -= Qty
                        print("Remaining stock : ",stock[product_name]["Qty"])
                    else:
                        print("Insufficient stock")
                else:
                    print("product not found")

            elif customer_choice == 3:
                print("welcome to your cart")
                if cart == {}:
                    print("your cart is empty")
                else:
                    for k in cart.keys():
                        print("Product:", k)
                        print("Quantity:", cart[k]["Qty"])
                        print("Price:", cart[k]["price"])

            elif customer_choice == 4:
                customer_flag = False
            else:
                print("enter valid choice")

    elif choice ==3 :
        status = False
        
    else:
        print("invalid input")