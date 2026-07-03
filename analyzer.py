import pandas as pd

df=pd.read_csv("sales.csv")

print("-----SALES DATA ANALYZER-----")

while True:
    
    print("\n1.View Sales Data")
    print("2.Total Products")
    print("3.Total Revenue")
    print("4.Most Expensive Product")
    print("5.Cheapest Product")
    print("6.Products By Category")
    print("7.Sort Products By Price")
    print("8.Average Product Price")
    print("9.Highest Revenue Product")
    print("10.Exit")
    
    choice=int(input("Enter Choice:"))
    
    if choice==1:
        print(df)
        
    elif choice==2:
        print(len(df))
        
    elif choice==3:
        total_revenue=df["Quantity"]*df["Price"]
        print("Total Revenue:",total_revenue.sum())
        
    elif choice==4:
        expensive_product=df[df["Price"]==df["Price"].max()]
        print(expensive_product)
        
    elif choice==5:
        cheapest_product=df[df["Price"]==df["Price"].min()]
        print(cheapest_product)
        
    elif choice==6:
        category=input("Enter Category:").capitalize()
        product=df[df["Category"]==category]
        
        if product.empty:
            print("No Products Found!")
        else:
            print(product)
            
    elif choice==7:
        
        print("1.Ascending Order")
        print("2.Descending Order")
        
        order=int(input("Choose Order:"))
        
        if order==1:
            ascen_sort=df.sort_values("Price")
            print("\n",ascen_sort)
        elif order==2:
            descen_sort=df.sort_values("Price", ascending=False)
            print("\n",descen_sort)
        else:
            print("Invalid Order")
            
    elif choice==8:
        avg_price=df["Price"].mean()
        print("Average Product Price",avg_price)
        
    elif choice==9:
        df["Revenue"]=df["Quantity"]*df["Price"]
        highest_revenue=df[df["Revenue"]==df["Revenue"].max()]
        print("\nHighest Revenue:\n",highest_revenue)
                 
    elif choice==10:
        print("Exited!")
        break
    
    else:
        print("Invalid Choice!")
    
