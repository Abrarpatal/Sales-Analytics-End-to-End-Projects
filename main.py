import pandas as pd

sales=pd.read_excel ("sales_data.xlsx")
product=pd.read_excel("product_master.xlsx")
salesperson=pd.read_excel("salesperson_master.xlsx")
customer=pd.read_excel("customer_data.xlsx")


#print("files loaded successfully")

#print("Sales columns:")

#print(sales.columns)


#print("\nSales Data")
#print(sales.head())

#print("\nProduct Master")
#print(product.head())
      
#print("\nSalesperson Master")
#print(salesperson.head())

#print("\nCustomer Data")
#print(customer.head())

sales_product=sales.merge(
    product,
    on="Products",
    how="left"

)

print("\nMerger Data")
print(sales_product.head())

sales_product_person=sales_product.merge (
    salesperson,
    on="Sales Person",
    how="left"

)

print("\nSales+Product+Salesperson")
print(sales_product_person.head())


sales_complete = sales_product_person.merge(
    customer,
    on="Customer ID",
    how="left"
)

print("\nComplete Master Data")
print(sales_complete.head())

total_sales= sales["Sales"].sum()

print("\nTotal Sales:")
print(total_sales)

Total_sales = sales_product_person["Sales"].sum()

print("\n--- TOTAL SALES ---")
print(total_sales)

total_sales = sales_product_person["Sales"].sum()

total_orders = len(sales_product_person)

print("\n--- KPI SUMMARY ---")
print("Total Sales:", total_sales)
print("Total Orders:", total_orders)


top_products = (
    sales_product_person.groupby("Products")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n--- TOP 10 PRODUCTS ---")
print(top_products.head(10))


top_region = (
    sales_product_person.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n--- REGION SALES ---")
print(top_region)

top_salesperson = (
    sales_product_person.groupby("Sales Person")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\n--- TOP SALESPERSON ---")
print(top_salesperson.head(10))

with pd.ExcelWriter("sales_report.xlsx") as writer:

    sales_product_person.to_excel(
        writer,
        sheet_name="Merged Data",
        index=False
    )

    top_products.to_excel(
        writer,
        sheet_name="Top Products"
    )

    top_region.to_excel(
        writer,
        sheet_name="Region Sales"
    )

    top_salesperson.to_excel(
        writer,
        sheet_name="Top Salesperson"
    )

print("sales_report.xlsx created successfully!")

with pd.ExcelWriter("sales_report.xlsx") as writer:

    sales_product_person.to_excel(
        writer,
        sheet_name="Merged Data",
        index=False
    )

    top_products.to_excel(
        writer,
        sheet_name="Top Products"
    )

    top_region.to_excel(
        writer,
        sheet_name="Region Sales"
    )

    top_salesperson.to_excel(
        writer,
        sheet_name="Top Salesperson"
    )

print("Data successfully exported to sales_report.xlsx")








