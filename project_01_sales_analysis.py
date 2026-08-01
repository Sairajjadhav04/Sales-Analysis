
import pandas as pd  
import matplotlib.pyplot as plt 

FILE_NAME="sales_records.csv"
def add_record():
    order_id = int(input("Enter Order ID: "))
    date = input("Enter Date (YYYY-MM-DD): ")
    customer = input("Enter Customer Name: ")
    product = input("Enter Product Name: ")
    quantity = int(input("Enter Quantity: "))
    price = float(input("Enter Price: "))

    new_data = pd.DataFrame({
        "OrderID": [order_id],
        "Date": [date],
        "Customer": [customer],
        "Product": [product],
        "Quantity": [quantity],
        "Price": [price]
    })

    new_data.to_csv(FILE_NAME, mode='a', header=False, index=False, lineterminator='\n')
    print("Record added successfully!")

def load_file ():
    df = pd.read_csv(FILE_NAME)
    df.drop_duplicates(inplace=True)
    df.dropna(inplace=True)
    df['Date']= pd.to_datetime(df['Date'])
    df['Total_Sales']=df['Quantity']*df['Price']
    return df

#Finding total sales per month 
def sales_month ():
    df=load_file ()
    df['Month']=df['Date'].dt.strftime("%B")
    monthlysales = df.groupby('Month')['Total_Sales'].sum()
    print("\nTotal sales by month")
    print(monthlysales)

#Identify Best-Selling Products
def best_selling_products ():
    df=load_file ()
    best_sells = df.groupby('Product')['Quantity'].sum().sort_values(ascending=False)
    print("\nBest selling products :" )
    print(best_sells)

# Calculate Average Order Value
def average_calc ():
    df=load_file ()
    average = df['Total_Sales'].mean()
    print("\nAverage value of total sales are as follows :- ")
    print(round (average,2))

#Determine Top Customers
def top_customer ():
    df=load_file ()
    top_customer = df.groupby('Customer')['Total_Sales'].sum().sort_values(ascending=False)
    print("\n Top customer is :")
    print(top_customer)

#monthly sales plot 

def show_graphs ():
    df = load_file ()

    df["Month"] = df["Date"].dt.month_name()
    monthlysales = df.groupby("Month")["Total_Sales"].sum()

    while True:
        print("\n\tGRAPH MENU")
        print("1. Line Graph")
        print("2. Bar Graph")
        print("3. Pie Chart")
        print("4. Histogram")
        print("5. Back")
        choice = input("Enter choice: ")
        # Line Graph
        if choice == "1":
            monthlysales.plot(
                kind="line",
                marker="o",
                color="blue",
                figsize=(8,5)
            )
            plt.title("Monthly Sales Trend")
            plt.xlabel("Month")
            plt.ylabel("Sales")
            plt.grid(True)
            plt.show()
        # Bar Graph
        elif choice == "2":
            monthlysales.plot(
                kind="bar",
                color="green")
            plt.title("Monthly Sales Bar Chart")
            plt.xlabel("Month")
            plt.ylabel("Sales")
            plt.show()
        # Pie Chart
        elif choice == "3":
            monthlysales.plot(
                kind="pie",
                autopct="%1.1f%%")
            plt.title("Monthly Sales Distribution")
            plt.ylabel("")
            plt.show()
        # Histogram Graph
        elif choice == "4":
            df["Total_Sales"].plot(
                kind="hist",
                bins=10,
                color="orange",
                edgecolor="black")
            plt.title("Distribution of Order Sales")
            plt.xlabel("Sales Amount")
            plt.ylabel("Frequency")
            plt.show()
        elif choice == "5":
            break
        else:
            print("Invalid Choice")

while True:

    print("\n\tSALES ANALYSIS SYSTEM\n")
    print("\n1.Add New Record")
    print("\n2.View Monthly Sales")
    print("\n3.Best Selling Products")
    print("\n4.Average Order Value")
    print("\n5.Top Customers")
    print("\n6.Sales Graphs Analysis")
    print("\n7.Exit")

    choice = int(input("\nEnter your choice: "))
    if choice == 1 :
        add_record()
    elif choice == 2 :
        sales_month ()
    elif choice == 3 :
        best_selling_products ()
    elif choice == 4 :
        average_calc ()
    elif choice == 5 :
        top_customer ()
    elif choice == 6 :
        show_graphs ()
    elif choice == 7:
        print("Thank You,Visit again")
        break
    else:
        print("Invalid Choice")